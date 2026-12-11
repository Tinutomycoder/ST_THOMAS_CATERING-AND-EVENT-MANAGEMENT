# ST_THOMAS_CATERING-AND-EVENT-MANAGEMENT

## ST.THOMAS CATERING - Django Project Setup Guide

## 📋 Project Overview
This is a Django-based catering management system with user authentication, menu browsing, and booking functionality.

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8 or higher installed on your system
- pip (Python package installer)

### Step 1: Extract the Project
Extract the `catering_project` folder to your desired location.

### Step 2: Create Virtual Environment
Open terminal/command prompt in the `catering_project` folder and run:

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
With the virtual environment activated, install required packages:
```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations
```bash
python manage.py migrate
```

### Step 5: Create Admin/Superuser (Optional)
To access the Django admin panel:
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

### Step 6: Start the Development Server
```bash
python manage.py runserver
```

### Step 7: Access the Application
Open your web browser and go to:
- **Main Site:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## 📁 Project Structure
```
catering_project/
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── db.sqlite3            # SQLite database
├── README.md             # This file
├── bookings/             # Main application
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # URL routing
│   ├── admin.py          # Admin configuration
│   ├── templates/        # HTML templates
│   └── migrations/       # Database migrations
└── catering_site/        # Project settings
    ├── settings.py       # Django settings
    ├── urls.py           # Root URL configuration
    └── wsgi.py           # WSGI configuration
```

## 🎯 Key Features
- **User Registration & Login:** Email-based authentication
- **Dashboard:** Personalized user dashboard with booking history
- **Menu Browsing:** 6 catering packages (Standard, Premium, Deluxe, Budget, Wedding, Corporate)
- **Booking System:** Package-specific booking with date, guest count, and contact details
- **Responsive Design:** Works on desktop, tablet, and mobile devices

## 🔧 Troubleshooting

### Port Already in Use
If you see "Error: That port is already in use":
```bash
# On Linux/Mac
lsof -ti:8000 | xargs kill -9

# On Windows
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

### Missing Dependencies
If you encounter import errors:
```bash
pip install -r requirements.txt --upgrade
```

### Database Issues
If you have database problems, reset it:
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## 📝 Default Test User
You can create a test user through the registration page or create one via Django admin panel.

## 🎨 Pages Available
1. **Landing Page** (`/`) - Public homepage
2. **Login** (`/login/`) - User login
3. **Registration** (`/registration/`) - New user signup
4. **Dashboard** (`/dashboard/`) - User dashboard (requires login)
5. **Menu** (`/menu/`) - Browse catering packages (requires login)
6. **Booking Form** (`/booking/?package=<name>`) - Book a specific package (requires login)

## 💡 Usage Tips
1. Register a new account first
2. Login with your credentials
3. Browse the menu page to see all packages
4. Click "Book This Menu" on any package
5. Fill out the booking form with event details
6. Submit to create a booking request

## 🛠️ Technology Stack
- **Backend:** Django 5.2.7
- **Database:** SQLite3
- **Frontend:** HTML, CSS (inline), JavaScript
- **Authentication:** Django built-in auth system

## 📞 Support
For any issues or questions, please refer to:
- Django Documentation: https://docs.djangoproject.com/
- Python Documentation: https://docs.python.org/

## ⚠️ Important Notes
- This is a development server - NOT for production use
- Keep your SECRET_KEY secure in production
- The included `db.sqlite3` may have test data - you can delete it and run migrations for a fresh database
- Virtual environment folder (`venv/` or `tinu/`) should NOT be included in the zip file

## 🎉 Enjoy!
The ST.THOMAS CATERING application is ready to use. Happy coding!
