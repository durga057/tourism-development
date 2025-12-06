🚀 STEP-BY-STEP EXECUTION GUIDE
════════════════════════════════════════════════════════════════════════════════

IMPORTANT: Python 3.8+ is REQUIRED

This guide shows exactly how to get your project running.


PART 1: INSTALL PYTHON (If Not Installed)
════════════════════════════════════════════════════════════════════════════════

STEP 1: Go to Python Website
  1. Open browser
  2. Go to: https://www.python.org/downloads/
  3. Click big yellow "Download Python 3.11" button

STEP 2: Run Python Installer
  1. Find the downloaded installer file
  2. Double-click it to open
  3. Wait for installer window to appear

STEP 3: ⚠️ CRITICAL: Add to PATH
  This is the MOST IMPORTANT STEP!
  
  1. You should see a checkbox that says:
     "Add Python 3.x to PATH"
  
  2. ☑️ CHECK THIS BOX (if not already checked)
  
  3. If you see another option, also check:
     "Install launcher for all users" (optional)

STEP 4: Click Install Now
  1. Click "Install Now" button
  2. Wait for installation (2-3 minutes)
  3. You should see "Setup was successful"

STEP 5: Verify Installation
  1. Open PowerShell or Command Prompt
  2. Type: python --version
  3. Press Enter
  4. Should show: Python 3.11.x (or similar)
  5. If you see this, Python is installed ✓


PART 2: QUICK EXECUTION (Easiest Way)
════════════════════════════════════════════════════════════════════════════════

If you have Python installed, this is the fastest way:

OPTION A: Using Batch File (Automatic)
─────────────────────────────────────────────────────

1. Open File Explorer
2. Navigate to project folder:
   C:\Users\Surya\OneDrive\Documents\hackathon

3. Double-click: RUN_SERVER.bat
   
4. Wait for automated setup and browser to open

5. You should see website at: http://127.0.0.1:5000

Done! That's all! ✓


OPTION B: Using PowerShell Script (Automatic)
──────────────────────────────────────────────────

1. Right-click on desktop
2. Click: "Open PowerShell window here"

3. Navigate to project:
   cd "C:\Users\Surya\OneDrive\Documents\hackathon"

4. Run the script:
   .\RUN_SERVER.ps1

5. If you get security error, run this first:
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

6. Then run the script again

7. Browser should open automatically

Done! ✓


OPTION C: Manual Step-by-Step (Most Control)
───────────────────────────────────────────────

STEP 1: Open PowerShell
  1. Press: Windows Key + X
  2. Click: "Windows PowerShell" or "Terminal"
  3. Window opens

STEP 2: Navigate to Project
  Copy and paste this (right-click → paste):
  cd "C:\Users\Surya\OneDrive\Documents\hackathon"
  
  Press Enter

STEP 3: Install Dependencies
  Copy and paste:
  pip install -r requirements.txt
  
  Press Enter
  Wait for: "Successfully installed..." messages

STEP 4: Start Server
  Type:
  python app.py
  
  Press Enter

STEP 5: Check for Success
  Look for:
  "Running on http://127.0.0.1:5000"
  
  If you see this, SUCCESS! ✓

STEP 6: Open Website
  1. Open web browser (Chrome, Firefox, Edge, Safari)
  2. Go to: http://127.0.0.1:5000
  3. Website should load


STEP 7: Test the Platform
  Try these:
  
  1. Click "Sign Up"
  2. Register with:
     Name: Test User
     Email: test@example.com
     Password: Test123
  3. Click "Register"
  4. Login with same credentials
  5. Click on "Dashboard"
  6. Select a city and search for hotels
  7. Try making a test booking

  If all works = EVERYTHING IS RUNNING ✓


PART 3: TROUBLESHOOTING
════════════════════════════════════════════════════════════════════════════════

PROBLEM: "python is not recognized"
─────────────────────────────────────────────────────

This means Python is not in your PATH.

SOLUTION 1: Install Python Again (Recommended)
  1. Go to https://www.python.org/downloads/
  2. Download latest Python
  3. Run installer
  4. ☑️ CHECK "Add Python to PATH"
  5. Click Install
  6. Restart PowerShell
  7. Try again

SOLUTION 2: Use Full Path to Python
  If Python is installed but not in PATH:
  
  1. Find Python location (usually one of these):
     C:\Program Files\Python311\
     C:\Users\YourName\AppData\Local\Programs\Python\Python311\
  
  2. Use full path:
     C:\Program Files\Python311\python.exe app.py
  
  3. Or to install packages:
     C:\Program Files\Python311\python.exe -m pip install -r requirements.txt

SOLUTION 3: Use py Launcher
  Windows has a Python launcher built-in:
  
  py -3 --version
  (should show Python version)
  
  py -3 -m pip install -r requirements.txt
  py -3 app.py


PROBLEM: "No module named 'flask'"
─────────────────────────────────────────────────────

This means packages didn't install.

SOLUTION:
  1. Make sure you're in project folder
     (should have app.py in current directory)
  
  2. Run:
     pip install -r requirements.txt
  
  3. Wait for all 4 packages:
     ✓ Flask-2.3.0
     ✓ Flask-CORS-4.0.0
     ✓ PyJWT-2.8.0
     ✓ Werkzeug-2.3.0
  
  4. Try again:
     python app.py


PROBLEM: "Address already in use" or "Port 5000 in use"
─────────────────────────────────────────────────────────

Another program is using port 5000.

SOLUTION 1: Kill Program Using Port 5000
  1. Open PowerShell as Administrator
  2. Run:
     netstat -ano | findstr :5000
  3. Find the PID (number in last column)
  4. Run:
     taskkill /PID <number> /F
  5. Try again:
     python app.py

SOLUTION 2: Use Different Port
  1. Open app.py in text editor
  2. Find line:
     app.run(debug=True, host='0.0.0.0', port=5000)
  3. Change 5000 to 5001:
     app.run(debug=True, host='0.0.0.0', port=5001)
  4. Save file
  5. Run:
     python app.py
  6. Go to:
     http://127.0.0.1:5001


PROBLEM: Website shows blank page or errors
─────────────────────────────────────────────────────

Check browser console for errors:

  1. Press F12 (opens Developer Tools)
  2. Click "Console" tab
  3. Look for red error messages
  4. Screenshot if needed
  5. Check if Flask server is still running
  6. Check Flask output in PowerShell for errors


PROBLEM: Can't register or login
─────────────────────────────────────────────────────

Check these:

  1. Make sure Flask server is running
     (PowerShell shows "Running on http://...")
  
  2. Check database was created
     (should see india_travel.db in project folder)
  
  3. Clear browser cache
     Press: CTRL + SHIFT + Delete
     Select "All time" and click "Clear"
  
  4. Try in incognito/private window
  
  5. Check Flask logs for errors
     Look at PowerShell output


PROBLEM: Database file doesn't exist
─────────────────────────────────────────────────────

The database should auto-create on first run.

If it doesn't:

  1. Make sure server started successfully
  2. Check Flask output for errors
  3. Make sure india_travel_db.py exists
  4. Try restarting server
  5. Check file permissions (should allow creating files)


PROBLEM: "ModuleNotFoundError"
─────────────────────────────────────────────────────

Some module is missing.

SOLUTION:
  1. Note which module is missing from error message
  2. Run:
     pip install <module-name>
  
  3. For example:
     pip install Flask
     pip install PyJWT
     pip install Flask-CORS


PROBLEM: Server starts but website won't load
─────────────────────────────────────────────────────

Try these:

  1. Check URL is correct:
     http://127.0.0.1:5000
     (not localhost, not http://localhost:5000)
  
  2. Wait 3-5 seconds on first load
  
  3. Clear browser cache (CTRL + SHIFT + Delete)
  
  4. Try different browser
  
  5. Check Flask is still running in PowerShell
  
  6. Restart Flask server (CTRL+C then python app.py)


PART 4: SUCCESS INDICATORS
════════════════════════════════════════════════════════════════════════════════

You'll know it's working when you see:

In PowerShell:
  ✓ "Running on http://127.0.0.1:5000"
  ✓ No red error messages
  ✓ Server stays running (doesn't exit)

In Browser:
  ✓ Website loads
  ✓ Sanchari logo visible
  ✓ Can click buttons
  ✓ Can register account
  ✓ Can login
  ✓ Dashboard loads
  ✓ Can search hotels/restaurants

In File System:
  ✓ india_travel.db file created (should be > 1MB)
  ✓ File size increases as you use app


PART 5: NEXT STEPS
════════════════════════════════════════════════════════════════════════════════

Once it's running:

1. EXPLORE THE PLATFORM
   • Register account
   • Search hotels by city
   • Search restaurants
   • Search attractions
   • View deals
   • Make test bookings

2. TEST FEATURES
   • Try different cities
   • Check all booking types
   • View booking confirmation
   • Check user profile
   • Test logout and login

3. CHECK MOBILE VIEW
   • Press F12 in browser
   • Click phone icon (mobile view)
   • Check if responsive

4. REVIEW CODE
   • Open app.py to see backend logic
   • Open travel-dashboard.html to see frontend
   • Open js/india-sdk.js to see API calls
   • Open india_travel_db.py to see database

5. CUSTOMIZE (Optional)
   • Change colors in travel-dashboard.html
   • Add more hotels/restaurants in india_travel_db.py
   • Modify prices
   • Add new features

6. STOP SERVER (When Done)
   • Go to PowerShell
   • Press CTRL + C
   • Type: y (if asked)
   • Server stops

7. DEPLOY (When Ready)
   • See deployment guide in documentation
   • Can deploy to Heroku, AWS, Azure, etc.


PART 6: QUICK REFERENCE
════════════════════════════════════════════════════════════════════════════════

Project Folder:
  C:\Users\Surya\OneDrive\Documents\hackathon

Key Files:
  app.py - Flask backend
  india_travel_db.py - Database
  travel-dashboard.html - Main UI
  requirements.txt - Dependencies

Website URL:
  http://127.0.0.1:5000

To Start:
  python app.py

To Stop:
  CTRL + C in PowerShell

Test Login:
  Email: test@example.com
  Password: Test@123
  (Register first)

Database File:
  india_travel.db (auto-created)


════════════════════════════════════════════════════════════════════════════════

QUICK START SUMMARY:

1. Install Python 3.8+ (if needed)
   ☑️  Check "Add Python to PATH" during installation

2. Open PowerShell in project folder

3. Run: pip install -r requirements.txt

4. Run: python app.py

5. Open: http://127.0.0.1:5000

6. Register and explore!

That's it! You're done! 🎉

════════════════════════════════════════════════════════════════════════════════

Need more help? Check:
  • EXECUTION_GUIDE.md - Detailed troubleshooting
  • INDIA_TRAVEL_SETUP.md - Full setup documentation
  • README_COMPLETE.md - Feature overview
  • QUICK_START_TRAVEL.md - Quick reference

════════════════════════════════════════════════════════════════════════════════
