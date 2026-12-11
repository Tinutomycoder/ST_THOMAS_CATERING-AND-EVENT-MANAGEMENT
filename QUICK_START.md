# 🚀 QUICK START GUIDE

## For Your Friend - Super Easy Setup!

### ✅ What You Need:
- Python 3.8+ installed ([Download here](https://www.python.org/downloads/))
- Internet connection (for installing packages)
- 5 minutes of time!

---

### 📦 Step 1: Extract the Zip File
Extract `catering_project` folder to any location you want.

---

### 🎯 Step 2: One-Click Setup!

**For Windows Users:**
1. Open the `catering_project` folder
2. **Double-click `setup.bat`**
3. Wait for it to finish (it will install everything automatically)

**For Linux/Mac Users:**
1. Open terminal in the `catering_project` folder
2. Run: `bash setup.sh`
3. Wait for it to finish

---

### ▶️ Step 3: Start the Server

**For Windows:**
```
venv\Scripts\activate
python manage.py runserver
```

**For Linux/Mac:**
```
source venv/bin/activate
python manage.py runserver
```

---

### 🌐 Step 4: Open the Website
Open your browser and go to: **http://127.0.0.1:8000/**

---

## 🎉 That's It! You're Done!

### First Time Using:
1. Click "Register" to create an account
2. Login with your credentials
3. Browse the menu and book packages!

### To Stop the Server:
Press `Ctrl+C` in the terminal

---

## ❓ Having Issues?

### "Python not found"
- Install Python from python.org
- During installation, check "Add Python to PATH"

### "Port already in use"
Someone else is using port 8000. Run:
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Other Problems?
Check the detailed **README.md** file in the project folder.

---

## 📁 Important Files:
- `setup.bat` / `setup.sh` - One-click setup script
- `README.md` - Detailed documentation
- `requirements.txt` - List of Python packages
- `db.sqlite3` - Database file
- `manage.py` - Django management script

---

**Enjoy the ST.THOMAS CATERING app! 🍽️**
