@echo off
REM Setup script for ST.THOMAS CATERING project (Windows)

echo ==========================================
echo ST.THOMAS CATERING - Setup Script
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo Y Python found
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Run migrations
echo Running database migrations...
python manage.py migrate

echo.
echo ==========================================
echo Y Setup Complete!
echo ==========================================
echo.
echo To start the server, run:
echo   venv\Scripts\activate
echo   python manage.py runserver
echo.
echo Then open: http://127.0.0.1:8000/
echo.
echo To create an admin user (optional):
echo   python manage.py createsuperuser
echo.
pause
