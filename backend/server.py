from fastapi import FastAPI, APIRouter
from starlette.middleware.cors import CORSMiddleware
import aiosqlite
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).parent
DB_PATH = ROOT_DIR / "contacts.db"

app = FastAPI()
api_router = APIRouter(prefix="/api")

# Models
class ContactInquiry(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    message: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

class ContactCreate(BaseModel):
    name: str
    email: str
    message: str

# Initialize database
async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS contacts (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        await db.commit()

@app.on_event("startup")
async def startup():
    await init_db()

# Routes
@api_router.get("/")
async def root():
    return {"message": "UAV Technology API"}

@api_router.post("/contact", response_model=ContactInquiry)
async def create_contact(input: ContactCreate):
    contact = ContactInquiry(
        name=input.name,
        email=input.email,
        message=input.message
    )
    
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            'INSERT INTO contacts (id, name, email, message, timestamp) VALUES (?, ?, ?, ?, ?)',
            (contact.id, contact.name, contact.email, contact.message, contact.timestamp)
        )
        await db.commit()
    
    return contact

@api_router.get("/contacts", response_model=List[ContactInquiry])
async def get_contacts():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('SELECT * FROM contacts ORDER BY timestamp DESC')
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
