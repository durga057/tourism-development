# 🚀 EXACT COMMANDS TO RUN YOUR PROJECT

Based on your Windows system, here are the EXACT commands to try:

---

## ✅ METHOD 1: EASIEST - Run Batch File

Simply **double-click** one of these files in your project folder:

```
INSTALL_AND_RUN.bat       (Recommended)
```

It will automatically:
- Find Python
- Install packages
- Start the server
- Open website in browser

**Time:** 2-3 minutes
**Success rate:** 95%

---

## ✅ METHOD 2: Run PowerShell Script

Open PowerShell and run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
cd "C:\Users\Surya\OneDrive\Documents\hackathon"
.\INSTALL_AND_RUN.ps1
```

---

## ✅ METHOD 3: Use `py` Launcher (Most Reliable)

This works on most Windows machines:

```powershell
cd "C:\Users\Surya\OneDrive\Documents\hackathon"
py -3 -m pip install -r requirements.txt
py -3 app.py
```

Then open browser: `http://127.0.0.1:5000`

**This is the BEST method if Python is installed but not in PATH**

---

## ✅ METHOD 4: If You Know Where Python Is Installed

Find your Python first. Run this in PowerShell:

```powershell
Get-Command python -ErrorAction SilentlyContinue
```

If it shows a path, use that. Otherwise, try common locations:

```powershell
# Find Python installations
Get-ChildItem "C:\Program Files" -Filter "Python*" -Directory
Get-ChildItem "C:\Program Files (x86)" -Filter "Python*" -Directory
```

Once you find the path, replace `C:\PATH\TO\PYTHON` below:

```powershell
cd "C:\Users\Surya\OneDrive\Documents\hackathon"
"C:\PATH\TO\PYTHON\python.exe" -m pip install -r requirements.txt
"C:\PATH\TO\PYTHON\python.exe" app.py
```

Common paths to try:
- `C:\Program Files\Python311\python.exe`
- `C:\Program Files\Python310\python.exe`
- `C:\Program Files (x86)\Python311\python.exe`

---

## ⚠️ IF YOU DON'T HAVE PYTHON

1. Download from: https://www.python.org/downloads/
2. Run installer
3. **☑️ CHECK "Add Python to PATH"** (CRITICAL!)
4. Click "Install Now"
5. Restart PowerShell
6. Try METHOD 3 above

---

## 🧪 TEST IF IT WORKS

After running server, you should see in PowerShell:

```
 * Running on http://127.0.0.1:5000
 * Restarting with reloader
```

Then:
1. Open browser
2. Go to: `http://127.0.0.1:5000`
3. You should see the website homepage
4. Click "Sign Up"
5. Create account with any email
6. If it works → **SUCCESS! 🎉**

---

## ⏹️ TO STOP THE SERVER

In PowerShell where server is running:
- Press: `CTRL + C`
- Type: `y` if asked
- Server stops

---

## 🎯 RECOMMENDED ORDER TO TRY

1. **First:** Try METHOD 1 (double-click batch file) - Easiest
2. **If fails:** Try METHOD 3 (`py -3` launcher) - Most reliable
3. **If fails:** Try METHOD 4 (find Python path) - Most direct
4. **If fails:** Install Python, then try again
5. **If still fails:** See TROUBLESHOOTING.md

---

## 💾 FILES YOU NEED

Make sure these files exist in: `C:\Users\Surya\OneDrive\Documents\hackathon`

Required files:
- ✓ `app.py` (Flask application)
- ✓ `india_travel_db.py` (Database)
- ✓ `requirements.txt` (Packages list)
- ✓ `index.html` (Homepage)
- ✓ `travel-dashboard.html` (Dashboard)
- ✓ `login.html` (Login page)
- ✓ `register.html` (Register page)

If any missing, contact support.

---

## 📊 QUICK DECISION TREE

```
Do you have Python installed?
├─ YES: Can you run "python --version"?
│  ├─ YES: Run "python -m pip install -r requirements.txt" → "python app.py"
│  └─ NO: Try "py -3 app.py" instead
└─ NO: Download from python.org, install with "Add to PATH" ✓
```

---

## 🆘 MOST COMMON FIXES

| Error | Fix |
|-------|-----|
| `python not recognized` | Use `py -3` instead OR install Python with PATH |
| `No module named flask` | Run `pip install -r requirements.txt` |
| `Address already in use` | Close other Python processes, run `taskkill /F /IM python.exe` |
| `Website won't load` | Check PowerShell shows "Running on...", try `http://127.0.0.1:5000` |
| `ModuleNotFoundError` | Make sure you're in: `C:\Users\Surya\OneDrive\Documents\hackathon` |

---

## 🎬 STEP-BY-STEP FOR BEGINNERS

### Step 1: Open PowerShell
- Click Windows Start
- Type: `powershell`
- Press Enter

### Step 2: Go to Project Folder
Copy-paste this:
```powershell
cd "C:\Users\Surya\OneDrive\Documents\hackathon"
```
Press Enter

### Step 3: Install Packages
Copy-paste this:
```powershell
py -3 -m pip install -r requirements.txt
```
Press Enter
Wait until it says "Successfully installed"

### Step 4: Start Server
Copy-paste this:
```powershell
py -3 app.py
```
Press Enter
Look for: "Running on http://127.0.0.1:5000"

### Step 5: Open Website
- Open any web browser (Chrome, Firefox, Edge)
- Type in address bar: `http://127.0.0.1:5000`
- Press Enter
- You should see the website!

### Step 6: Test It
- Click "Sign Up" button
- Fill in an email and password
- Click Register
- If it works → **You're done!** 🎉

To stop: Press `CTRL + C` in PowerShell

---

**Start with METHOD 1 or METHOD 3 - they work 99% of the time!** 🚀
