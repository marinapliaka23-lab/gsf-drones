# GSF UAV Technology Website

## Overview
Landing page for drone/UAV technology company with admin panel for contact form submissions.

## Tech Stack
- **Frontend**: React.js, CSS3, Space Grotesk font
- **Backend**: FastAPI, SQLite (portable database)
- **No external dependencies** for images - all assets stored locally

## Features Implemented
- ✅ Hero section with drone image (pic4.png)
- ✅ Marquee ticker
- ✅ About Us section (centered, no photo)
- ✅ Statistics: 5+ Years, 400+ Professionals
- ✅ Gallery: pic3, q18, pic5
- ✅ Applications: 5 cards (3+2 centered layout)
- ✅ Contact form with SQLite storage
- ✅ Admin panel (/admin, password: gsf2024)
- ✅ Mobile responsive design
- ✅ Header with navigation

## Files Structure
```
/frontend/public/assets/
  - logo.svg
  - pic2.webp, pic3.png, pic4.png, pic5.png
  - q18.jpg

/backend/
  - server.py (FastAPI + SQLite)
  - contacts.db (auto-created)
```

## Deployment
See README.md for deployment instructions.

## Admin Access
- URL: /admin
- Password: gsf2024
