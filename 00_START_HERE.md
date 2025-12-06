═══════════════════════════════════════════════════════════════════════════════
                    ⚡ QUICK START - RUN THIS PROJECT NOW ⚡
═══════════════════════════════════════════════════════════════════════════════

👉 TL;DR (Too Long; Didn't Read) - 3 LINES ONLY:

  1. Install Python: https://www.python.org/downloads/ (Check "Add to PATH")
  2. Open PowerShell → cd C:\Users\Surya\OneDrive\Documents\hackathon
  3. Run: pip install -r requirements.txt && python app.py

Then open browser to: http://127.0.0.1:5000

═══════════════════════════════════════════════════════════════════════════════


🎯 DO THIS NOW (Pick ONE option):
═══════════════════════════════════════════════════════════════════════════════

OPTION 1: EASIEST (Automated Script)
─────────────────────────────────────────────────────────────────────────────

⬇️  JUST DO THIS:

1. Open File Explorer
2. Go to: C:\Users\Surya\OneDrive\Documents\hackathon
3. Double-click: RUN_SERVER.bat
4. Wait 1-2 minutes
5. Browser opens automatically → You're done! ✓

⏱️  Time: 2 minutes
✓ Works: If Python is installed and added to PATH


OPTION 2: MANUAL (Complete Control)
─────────────────────────────────────────────────────────────────────────────

📋 STEP-BY-STEP:

STEP 1: Check Python (5 seconds)
  • Open PowerShell
  • Type: python --version
  • Should show: Python 3.x.x
  • If error → Install Python first (see below)

STEP 2: Go to Project Folder (5 seconds)
  • Copy-paste this in PowerShell:
    cd "C:\Users\Surya\OneDrive\Documents\hackathon"
  • Press Enter

STEP 3: Install Packages (1 minute)
  • Type: pip install -r requirements.txt
  • Press Enter
  • Wait for "Successfully installed" messages

STEP 4: Start Server (2 seconds)
  • Type: python app.py
  • Press Enter
  • Look for: "Running on http://127.0.0.1:5000"

STEP 5: Open Website (2 seconds)
  • Open your browser (Chrome, Firefox, Edge)
  • Go to: http://127.0.0.1:5000
  • Website loads → You're done! ✓

⏱️  Time: 2 minutes total
✓ Works: If Python is installed


═══════════════════════════════════════════════════════════════════════════════

⚠️  DON'T HAVE PYTHON? INSTALL IT FIRST:
═══════════════════════════════════════════════════════════════════════════════

⬇️  INSTALL PYTHON (5 minutes):

1. Go to: https://www.python.org/downloads/
2. Click: "Download Python 3.11" (big yellow button)
3. Run installer when downloaded
4. ☑️  CHECK "Add Python to PATH" (IMPORTANT!)
5. Click: "Install Now"
6. Wait for "Setup was successful"
7. Close installer
8. Open new PowerShell
9. Try: python --version
10. Now follow OPTION 1 or OPTION 2 above


═══════════════════════════════════════════════════════════════════════════════

✅ WHAT TO EXPECT:
═══════════════════════════════════════════════════════════════════════════════

PowerShell Should Show:
┌─────────────────────────────────────────────────────────────┐
│ * Serving Flask app 'app'                                   │
│ * Running on http://127.0.0.1:5000                          │
│ (Press CTRL+C to quit)                                      │
└─────────────────────────────────────────────────────────────┘

Browser Should Show:
┌─────────────────────────────────────────────────────────────┐
│ Sanchari - Smart Tourism Platform                           │
│ Homepage with "Login" and "Sign Up" buttons                 │
└─────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════════════

🧪 TEST IT WORKS:
═══════════════════════════════════════════════════════════════════════════════

In browser, try:

✓ Click "Sign Up"
  → Register: test@example.com / Test123

✓ Click "Login"  
  → Login with same credentials

✓ See Dashboard
  → You're logged in!

✓ Select City
  → Click "Search"
  → See hotels/restaurants

✓ Click "Deals"
  → See special offers

✓ Try booking something
  → Fill out form

If all these work → EVERYTHING IS RUNNING ✓


═══════════════════════════════════════════════════════════════════════════════

🛑 SOMETHING NOT WORKING? QUICK FIXES:
═══════════════════════════════════════════════════════════════════════════════

"python not recognized"
→ Install Python with "Add to PATH" checked
→ Restart PowerShell after installing

"No module named 'flask'"
→ Run: pip install -r requirements.txt
→ Wait for it to complete

"Address already in use"
→ Port 5000 is taken
→ Run: netstat -ano | findstr :5000
→ Run: taskkill /PID <number> /F
→ Try again

"Website won't load"
→ Check PowerShell shows "Running on http://..."
→ Try: http://127.0.0.1:5000 (not localhost)
→ Clear browser cache: CTRL + SHIFT + Delete

"Can't login"
→ Register account first
→ Check email spelling
→ Make sure database exists (india_travel.db file)


═══════════════════════════════════════════════════════════════════════════════

⏹️  TO STOP THE SERVER:
═══════════════════════════════════════════════════════════════════════════════

In PowerShell where server is running:
1. Press: CTRL + C
2. Type: y (if asked)
3. Server stops


═══════════════════════════════════════════════════════════════════════════════

📚 FOR MORE DETAILS:
═══════════════════════════════════════════════════════════════════════════════

Quick guides:
  • STEP_BY_STEP.md - Complete step-by-step with screenshots
  • EXECUTION_GUIDE.md - Detailed troubleshooting
  • QUICK_START_TRAVEL.md - Quick reference commands

Full documentation:
  • INDIA_TRAVEL_SETUP.md - Complete setup guide
  • PLATFORM_COMPLETE.md - Full feature overview
  • README_COMPLETE.md - Visual guide


═══════════════════════════════════════════════════════════════════════════════

🎉 THAT'S IT! YOU'RE DONE!

Choose one method above and you'll have the project running in 2-5 minutes.

═══════════════════════════════════════════════════════════════════════════════

Questions? See STEP_BY_STEP.md or EXECUTION_GUIDE.md

Ready? Start with Option 1 or Option 2 above! 🚀

═══════════════════════════════════════════════════════════════════════════════
