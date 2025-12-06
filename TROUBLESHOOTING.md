# 🔧 Troubleshooting Guide - India Travel Platform

## ❌ Error: "python is not recognized"

### Solution 1: Install Python (If Not Installed)
1. Go to: https://www.python.org/downloads/
2. Download Python 3.11 (the big yellow button)
3. Run the installer
4. **☑️ VERY IMPORTANT: Check "Add Python to PATH"**
5. Click "Install Now"
6. Restart PowerShell/Command Prompt
7. Try again

### Solution 2: Use Python Full Path (If Already Installed)
If Python is installed but not in PATH:

**PowerShell:**
```powershell
$pythonPath = "C:\Users\Surya\AppData\Local\Programs\Python\Python311\python.exe"
if (Test-Path $pythonPath) {
    & $pythonPath -m pip install -r requirements.txt
    & $pythonPath app.py
} else {
    Write-Host "Python not found at default location"
}
```

**Command Prompt:**
```batch
"C:\Program Files\Python311\python.exe" -m pip install -r requirements.txt
"C:\Program Files\Python311\python.exe" app.py
```

### Solution 3: Use `py` Launcher (Windows Built-in)
```powershell
py -3 -m pip install -r requirements.txt
py -3 app.py
```

---

## ❌ Error: "No module named 'flask'"

This means packages aren't installed properly.

### Fix:
```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Then install requirements
python -m pip install -r requirements.txt
```

Or with full path:
```powershell
"C:\Program Files\Python311\python.exe" -m pip install -r requirements.txt
```

---

## ❌ Error: "Address already in use (port 5000)"

Flask server is already running on port 5000.

### Solution 1: Find and Kill Process
**PowerShell:**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with the number shown)
taskkill /PID <PID> /F

# Try again
python app.py
```

### Solution 2: Use Different Port
Edit `app.py` and change:
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

Then go to: http://127.0.0.1:5001

---

## ❌ Error: "ModuleNotFoundError: No module named 'india_travel_db'"

The `india_travel_db.py` file is missing or in wrong location.

### Fix:
1. Make sure you're in correct directory: `C:\Users\Surya\OneDrive\Documents\hackathon`
2. Check `india_travel_db.py` exists in that folder
3. Run from correct directory:
```powershell
cd "C:\Users\Surya\OneDrive\Documents\hackathon"
python app.py
```

---

## ❌ Error: "Cannot open database"

Database file can't be created or accessed.

### Fix:
1. Check folder permissions - folder should be writable
2. Delete old database: `del india_travel.db`
3. Run app - it will auto-create new database:
```powershell
python app.py
```

---

## ❌ Website Won't Load (Browser shows error)

### Step 1: Check Server is Running
In PowerShell, you should see:
```
* Running on http://127.0.0.1:5000
```

If not showing, server didn't start properly. See errors above.

### Step 2: Try Different URLs
- `http://127.0.0.1:5000` (recommended)
- `http://localhost:5000` (if above doesn't work)
- `http://192.168.x.x:5000` (your IP address, only if accessing from another computer)

### Step 3: Clear Browser Cache
- Press: `CTRL + SHIFT + Delete`
- Select "All time"
- Check "Cookies and other site data"
- Click "Clear data"
- Refresh page: `F5`

### Step 4: Try Different Browser
- Try Chrome, Firefox, or Edge
- Disable extensions

---

## ❌ Login/Registration Not Working

### Fix:
1. Make sure server is running (check PowerShell)
2. Check database is created: `india_travel.db` file exists
3. Open browser console: `F12` → `Console` tab
4. Look for error messages
5. Try in Incognito/Private window

---

## ✅ HOW TO KNOW IT'S WORKING

**PowerShell Shows:**
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

**Browser Shows:**
- Sanchari homepage OR
- Dashboard if already logged in

**Test It:**
1. Click "Sign Up"
2. Enter email: `test@example.com`
3. Enter password: `Test@123`
4. Click "Register"
5. Should see "Registration successful"

---

## 🆘 STILL NOT WORKING?

Try the automated scripts:

### Option 1: Batch File (Easiest)
```
Double-click: INSTALL_AND_RUN.bat
```

### Option 2: PowerShell Script
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\INSTALL_AND_RUN.ps1
```

### Option 3: Manual Full Path
Find your Python location first. Common paths:
- `C:\Program Files\Python311\python.exe`
- `C:\Program Files (x86)\Python311\python.exe`
- `C:\Users\YourUsername\AppData\Local\Programs\Python\Python311\python.exe`

Then run:
```powershell
"C:\Path\To\Python\python.exe" -m pip install -r requirements.txt
"C:\Path\To\Python\python.exe" app.py
```

Replace `C:\Path\To\Python` with your actual Python path.

---

## 📞 Quick Checklist

- [ ] Python installed
- [ ] Python added to PATH (or using full path)
- [ ] In correct directory: `C:\Users\Surya\OneDrive\Documents\hackathon`
- [ ] Ran: `pip install -r requirements.txt`
- [ ] Ran: `python app.py`
- [ ] PowerShell shows "Running on http://127.0.0.1:5000"
- [ ] Browser can reach http://127.0.0.1:5000
- [ ] Database file `india_travel.db` was created

If all checked ✓, then click "Sign Up" to test!

---

## 💡 Quick Commands Reference

```powershell
# Check Python version
python --version

# Go to project directory
cd "C:\Users\Surya\OneDrive\Documents\hackathon"

# Install packages
pip install -r requirements.txt

# Start server
python app.py

# Check if port 5000 is in use
netstat -ano | findstr :5000

# Kill process on port 5000 (replace PID with number)
taskkill /PID <PID> /F

# Use py launcher
py -3 --version
py -3 app.py
```

---

**Good luck! 🚀**

If you're still stuck, remember:
1. Make sure Python is installed
2. Make sure you're in the right folder
3. Make sure `pip install` completed successfully
4. Make sure Flask is running (check PowerShell output)
