⚡ HOW TO EXECUTE THIS PROJECT - COMPLETE GUIDE
═══════════════════════════════════════════════════════════════

📌 IMPORTANT: Python Not in PATH - SOLUTIONS BELOW

This guide helps you run the Sanchari Travel Platform properly.


SOLUTION 1: Install Python (Recommended)
═══════════════════════════════════════════════════════════════

STEP 1: Download Python
  1. Go to: https://www.python.org/downloads/
  2. Click: "Download Python 3.11" (or latest)
  3. Download the installer

STEP 2: Install Python
  1. Run the installer
  2. ⚠️ IMPORTANT: Check "Add Python to PATH"
  3. Click "Install Now"
  4. Wait for installation to complete

STEP 3: Verify Installation
  1. Open PowerShell/Command Prompt
  2. Run: python --version
  3. Should show: Python 3.x.x
  
  OR if above doesn't work, try:
     py --version

STEP 4: Install Dependencies
  1. Navigate to project folder
  2. Run: pip install -r requirements.txt
  3. Wait for all packages to install

STEP 5: Start Server
  1. Run: python app.py
  2. Wait for: "Running on http://127.0.0.1:5000"
  3. Open browser to that URL

⏱️ Time: ~10 minutes


SOLUTION 2: Use Full Python Path (If Python Already Installed)
═══════════════════════════════════════════════════════════════

IF you already have Python but it's not in PATH:

STEP 1: Find Python Installation
  1. Open File Explorer
  2. Check common locations:
     - C:\Users\[YourUsername]\AppData\Local\Programs\Python\Python311\
     - C:\Program Files\Python311\
     - C:\Program Files (x86)\Python311\

STEP 2: Copy Python Path
  Found it? Copy the full path (example):
  C:\Users\Surya\AppData\Local\Programs\Python\Python311

STEP 3: Install Dependencies Using Full Path
  Open PowerShell in project folder and run:
  
  C:\Path\To\Python\Scripts\pip install -r requirements.txt

STEP 4: Start Server Using Full Path
  Run:
  C:\Path\To\Python\python.exe app.py

STEP 5: Open Browser
  Go to: http://127.0.0.1:5000


SOLUTION 3: Use Python Launcher (Windows 10/11)
═══════════════════════════════════════════════════════════════

If you have Python installed anywhere:

STEP 1: Open PowerShell in project folder

STEP 2: Install Dependencies
  Run: py -3 -m pip install -r requirements.txt

STEP 3: Start Server
  Run: py -3 app.py

STEP 4: Check if it runs
  Should see: "Running on http://127.0.0.1:5000"

STEP 5: Open Browser
  Go to: http://127.0.0.1:5000


SOLUTION 4: Use Virtual Environment (Best Practice)
═══════════════════════════════════════════════════════════════

STEP 1: Open PowerShell in project folder

STEP 2: Create Virtual Environment
  py -3 -m venv venv

STEP 3: Activate Virtual Environment
  On Windows:
  .\venv\Scripts\Activate.ps1
  
  (If you get execution policy error, run:)
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  Then run activation again

STEP 4: Install Dependencies
  pip install -r requirements.txt

STEP 5: Start Server
  python app.py

STEP 6: See Success Message
  Should display: "Running on http://127.0.0.1:5000"

STEP 7: Open Browser
  Visit: http://127.0.0.1:5000

DEACTIVATE WHEN DONE:
  deactivate


EXECUTION CHECKLIST
═══════════════════════════════════════════════════════════════

Before Running:

[ ] Python 3.8+ is installed
    Check: python --version
    or: py --version

[ ] You're in project folder
    Check: Current folder contains app.py

[ ] requirements.txt exists
    Check: See the file in folder

[ ] Database file doesn't exist yet
    The database will be auto-created on first run

During Installation:

[ ] pip install command completes without errors
    Look for: "Successfully installed" message
    Don't worry about: warnings about deprecated packages

During Server Start:

[ ] No errors when starting app.py
[ ] See message: "Running on http://127.0.0.1:5000"
[ ] No "Address already in use" error

After Opening Browser:

[ ] Website loads successfully
[ ] You see homepage with "Sanchari" branding
[ ] Buttons like "Login" and "Sign Up" are visible


STEP-BY-STEP EXECUTION WALKTHROUGH
═══════════════════════════════════════════════════════════════

Follow these exact steps:

STEP 1: Verify Python Installation
─────────────────────────────────────
Open PowerShell and run:
  
  python --version

Expected Output:
  Python 3.8.0 (or higher)

If error, try:
  py --version

If still error → Go back and install Python (Solution 1)


STEP 2: Navigate to Project
─────────────────────────────────────
Open PowerShell and navigate:

  cd "C:\Users\Surya\OneDrive\Documents\hackathon"

Verify you're in right place:
  dir
  (Should see: app.py, index.html, travel-dashboard.html, etc.)


STEP 3: Check Requirements File
─────────────────────────────────────
Verify file exists:
  dir requirements.txt

Should see output with requirements.txt file


STEP 4: Install Python Packages
─────────────────────────────────────
Run one of these (choose based on your situation):

Option A - Direct (if python works):
  pip install -r requirements.txt

Option B - Using py launcher (Windows):
  py -3 -m pip install -r requirements.txt

Option C - Full path (if python is in custom location):
  C:\Path\To\Python\Scripts\pip install -r requirements.txt

Expected Output:
  Successfully installed Flask-2.3.0
  Successfully installed Flask-CORS-4.0.0
  Successfully installed PyJWT-2.8.0
  Successfully installed Werkzeug-2.3.0

If you see these 4 packages = SUCCESS ✓


STEP 5: Start Flask Server
─────────────────────────────────────
Run:
  python app.py

Or if python not found:
  py -3 app.py

Expected Output:
  * Serving Flask app 'app'
  * Running on http://127.0.0.1:5000
  (Press CTRL+C to quit)

If you see this = SUCCESS ✓

⚠️ IMPORTANT: Leave this PowerShell window OPEN
Don't close it - the server needs to keep running!


STEP 6: Open Website in Browser
─────────────────────────────────────
With server still running in PowerShell:

1. Open your web browser (Chrome, Firefox, Edge, Safari)
2. Go to: http://127.0.0.1:5000
3. Wait for page to load (might take 2-3 seconds)
4. You should see Sanchari homepage

If page doesn't load → Check PowerShell for errors


STEP 7: Register New Account
─────────────────────────────────────
1. Click "Sign Up" button
2. Fill in:
   - Name: Your name
   - Email: test@example.com
   - Password: Test@123
3. Click "Register"
4. Should see success message

If error → Check browser console (F12) for details


STEP 8: Login to Dashboard
─────────────────────────────────────
1. Click "Login" button
2. Enter:
   - Email: test@example.com
   - Password: Test@123
3. Click "Login"
4. Should see dashboard with sidebar

If works = SUCCESS ✓ Everything is running!


STEP 9: Test Features
─────────────────────────────────────
Try these to verify everything works:

[ ] Search Hotels
    - Select city from dropdown
    - Click Search
    - Should see hotel results

[ ] View Deals
    - Click "Deals" in sidebar
    - Should see special offers

[ ] Check Weather
    - Select city
    - Should show temperature and condition


STEP 10: Stop Server When Done
─────────────────────────────────────
When finished:
  1. Go back to PowerShell
  2. Press: CTRL + C
  3. Type: y (if asked)
  4. Server will stop


TROUBLESHOOTING
═══════════════════════════════════════════════════════════════

PROBLEM: "python is not recognized"
SOLUTION:
  Option 1: Install Python with PATH enabled
  Option 2: Use full path to python.exe
  Option 3: Use py -3 instead

PROBLEM: "No module named 'flask'"
SOLUTION:
  Run pip install -r requirements.txt again
  Make sure you're in project folder

PROBLEM: "Address already in use [Errno 48]"
SOLUTION:
  Port 5000 is taken by another process
  
  Option 1: Kill process on port 5000
    netstat -ano | findstr :5000
    taskkill /PID <PID> /F
  
  Option 2: Use different port
    Edit app.py
    Change: app.run(debug=True, host='0.0.0.0', port=5000)
    To: app.run(debug=True, host='0.0.0.0', port=5001)

PROBLEM: "Database error" or "Table doesn't exist"
SOLUTION:
  Delete: india_travel.db (if exists)
  Restart: python app.py
  Database will be auto-created with data

PROBLEM: Website loads but shows errors
SOLUTION:
  Open browser console: F12
  Check for error messages
  Verify Flask server is running
  Check Flask logs in PowerShell

PROBLEM: Can't register or login
SOLUTION:
  Make sure database created successfully
  Check Flask server logs for errors
  Try different email address
  Verify Flask is still running

PROBLEM: "Can't find index.html"
SOLUTION:
  Make sure you're in correct project folder
  Check that index.html exists in folder
  Run: dir index.html

PROBLEM: Page shows "Connection refused"
SOLUTION:
  Flask server might not be running
  Check PowerShell window
  Look for "Running on http://127.0.0.1:5000" message
  If not there, server hasn't started


VERIFICATION CHECKLIST
═══════════════════════════════════════════════════════════════

After completing all steps, verify:

Server Running:
  [ ] PowerShell shows "Running on http://127.0.0.1:5000"
  [ ] No red error messages in PowerShell
  [ ] Server is still running (haven't closed PowerShell)

Website Loads:
  [ ] Browser shows homepage
  [ ] Sanchari logo/title visible
  [ ] Navigation menu visible
  [ ] "Login" and "Sign Up" buttons visible

Database Created:
  [ ] File "india_travel.db" exists in project folder
  [ ] Size > 1MB (has data)

Registration Works:
  [ ] Can enter name, email, password
  [ ] Can click Register button
  [ ] See success or error message

Login Works:
  [ ] Can enter email and password
  [ ] Can click Login button
  [ ] Dashboard appears or error shows

Features Work:
  [ ] Can search hotels/restaurants
  [ ] Can see deals
  [ ] Can view profile
  [ ] Can logout

If ALL checkmarks = PROJECT IS RUNNING SUCCESSFULLY ✓


IMPORTANT NOTES
═══════════════════════════════════════════════════════════════

1. KEEP SERVER RUNNING
   Don't close PowerShell while testing - it closes the server

2. ONE TERMINAL IS ENOUGH
   You only need ONE PowerShell window with "python app.py" running
   Open browser in separate window

3. DATABASE AUTO-CREATES
   First run creates database with 25 hotels, 24 restaurants, 24 attractions
   Don't manually create anything

4. FILE LOCATIONS MATTER
   Must run command from project folder containing:
   - app.py
   - india_travel_db.py
   - requirements.txt
   - index.html
   - travel-dashboard.html

5. BROWSER CACHING
   If changes don't show, press: CTRL + SHIFT + Delete (clear cache)
   Or use private/incognito window

6. LOCALHOST ONLY
   Currently runs on your computer only (127.0.0.1:5000)
   To access from other computers, see deployment guide

7. FIRST LOAD SLOWER
   Database initialization might take 5-10 seconds on first run
   Subsequent loads are faster

8. PORT 5000
   Default port for Flask development
   If 5000 in use, modify app.py to use different port


QUICK COMMAND REFERENCE
═══════════════════════════════════════════════════════════════

Check Python Installed:
  python --version
  or
  py --version

Navigate to Project:
  cd "C:\Users\Surya\OneDrive\Documents\hackathon"

Check Files:
  dir

Install Dependencies:
  pip install -r requirements.txt
  or
  py -3 -m pip install -r requirements.txt

Start Server:
  python app.py
  or
  py -3 app.py

Open Website:
  http://127.0.0.1:5000

Stop Server:
  CTRL + C (in PowerShell)

Find Python Path:
  where python
  or
  Get-Command python


NEXT STEPS AFTER SUCCESSFUL RUN
═══════════════════════════════════════════════════════════════

Once you confirm the project is running:

1. Test all features (hotels, restaurants, attractions)
2. Create test bookings
3. Check responsive design (F12 → mobile view)
4. Review database (open india_travel.db with SQLite browser)
5. Explore code (read app.py, india_travel_db.py)
6. Customize (change colors, add data, modify features)
7. Deploy (when ready - see deployment guide in docs)


═══════════════════════════════════════════════════════════════

✅ SUMMARY:

1. Install Python 3.8+ (if not already)
2. Run: pip install -r requirements.txt
3. Run: python app.py
4. Visit: http://127.0.0.1:5000
5. Register & explore!

If any step fails, check troubleshooting section above.

═══════════════════════════════════════════════════════════════

Questions? Check README_COMPLETE.md or INDIA_TRAVEL_SETUP.md

Ready to execute? Start with SOLUTION 1 or SOLUTION 4 above.

Good Luck! 🚀
