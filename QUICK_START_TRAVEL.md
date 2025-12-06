⚡ QUICK REFERENCE - INDIA TRAVEL PLATFORM
═══════════════════════════════════════════════════════════════

🚀 START IN 30 SECONDS:
─────────────────────────────────────────────────────────────

1. pip install -r requirements.txt
2. python app.py
3. Open: http://127.0.0.1:5000
4. Register & Login
5. Search & Book!

That's it! 🎉


📂 IMPORTANT FILES:
─────────────────────────────────────────────────────────────

Backend System:
✓ app.py - Flask API server
✓ india_travel_db.py - Complete database with 25 hotels, 24 restaurants, 24 attractions

Frontend Pages:
✓ index.html - Homepage (landing page)
✓ travel-dashboard.html - Main dashboard (RECOMMENDED TO START)
✓ login.html - Login page
✓ register.html - Registration page

JavaScript:
✓ js/india-sdk.js - Complete API SDK

Documentation:
✓ INDIA_TRAVEL_SETUP.md - Full setup guide
✓ PLATFORM_COMPLETE.md - Complete overview
✓ API_SETUP_GUIDE.md - API documentation


🗄️ DATABASE INCLUDED:
─────────────────────────────────────────────────────────────

CITIES (8):
Delhi • Mumbai • Jaipur • Goa • Agra • Bangalore • Kolkata • Hyderabad

HOTELS (25):
Taj Hotel, Rambagh Palace, The Oberoi, Four Seasons, Aman Jaipur, etc.
Price: ₹6,000 - ₹55,000/night

RESTAURANTS (24):
Indian Accent, Mahesh Lunch Home, Niros, Paradise Biryani, etc.
Price: ₹200 - ₹3,000 average

ATTRACTIONS (24):
Taj Mahal, Hawa Mahal, Gateway of India, Charminar, etc.
Entry: ₹0 - ₹500


🔌 API ENDPOINTS:
─────────────────────────────────────────────────────────────

Auth:
POST /api/auth/register - Register user
POST /api/auth/login - Login user

Search:
GET /api/hotels/{city} - Get hotels
GET /api/restaurants/{city} - Get restaurants
GET /api/attractions/{city} - Get attractions

Bookings:
POST /api/bookings/hotel - Book hotel
POST /api/bookings/restaurant - Reserve restaurant
POST /api/bookings/attraction - Buy tickets

Info:
GET /api/cities - All cities
GET /api/states - All states
GET /api/deals/today - Today's deals
GET /api/trending - Trending destinations
GET /api/weather/{city} - Weather info


💻 JAVASCRIPT SDK:
─────────────────────────────────────────────────────────────

Usage: travelSDK.<method>()

Auth:
travelSDK.login(email, password)
travelSDK.register(name, email, password)
travelSDK.logout()

Search:
travelSDK.searchHotels(city, filters)
travelSDK.searchRestaurants(city, filters)
travelSDK.searchAttractions(city, category)
travelSDK.universalSearch(query, city)

Booking:
travelSDK.bookHotel(hotelId, checkIn, checkOut, guests)
travelSDK.bookRestaurant(restaurantId, date, time, guests)
travelSDK.bookAttractionTickets(attractionId, date, adults)

Real-time:
travelSDK.getTodaysDeals()
travelSDK.getTrendingDestinations()
travelSDK.getWeather(city)


🎨 DASHBOARD FEATURES:
─────────────────────────────────────────────────────────────

✓ Search Hotels/Restaurants/Attractions by City
✓ Multi-step Booking Wizard
✓ Real-time Deal Display
✓ User Profile Management
✓ Booking History
✓ Weather Information
✓ Trending Destinations
✓ Responsive Mobile Design


📊 EXAMPLE BOOKINGS:
─────────────────────────────────────────────────────────────

Hotel Booking:
- Select: Rambagh Palace, Jaipur
- Dates: Dec 20-23, 2025
- Guests: 2
- Cost: ₹25,000/night × 3 = ₹75,000
- Total (with 18% GST): ₹88,500

Restaurant Reservation:
- Select: Niros, Jaipur
- Date: Dec 21, 2025
- Time: 7:00 PM
- Guests: 4
- Cost: ₹600 avg × 4 = ₹2,400

Attraction Ticket:
- Select: Taj Mahal, Agra
- Date: Dec 22, 2025
- Adults: 2, Children: 1
- Cost: ₹250×2 + ₹125×1 = ₹625


🔑 TEST CREDENTIALS:
─────────────────────────────────────────────────────────────

You can:
1. Register new account via register.html
2. Or register via API:
   POST /api/auth/register
   {"name": "Test", "email": "test@example.com", "password": "Test@123"}


⚙️ CUSTOMIZATION:
─────────────────────────────────────────────────────────────

Change Colors:
Open travel-dashboard.html
Find: #667eea (primary), #764ba2 (secondary)
Replace with your colors

Add Hotels:
Edit india_travel_db.py
Update hotels_data list
Restart server

Change Prices:
Edit price_min, price_max in database
Restart to reload

Add Cities:
Add to cities list in app.py
Add hotels, restaurants, attractions to database


🐛 TROUBLESHOOTING:
─────────────────────────────────────────────────────────────

Port 5000 In Use?
→ taskkill /PID <pid> /F
→ Or change port in app.py

Module Not Found?
→ pip install -r requirements.txt

Database Error?
→ Delete india_travel.db
→ Restart app.py

Can't Login?
→ Register new account first
→ Check email/password spelling

API Returns 401?
→ Include auth token in header:
  Authorization: Bearer <token>


📈 MONITORING:
─────────────────────────────────────────────────────────────

Check Server:
→ http://127.0.0.1:5000/api/cities

Check Database:
→ View india_travel.db with SQLite browser

Check API:
→ Use Postman or curl
→ POST /api/auth/login to test

Check Frontend:
→ Open browser console (F12)
→ Check for JavaScript errors


🚢 PRODUCTION:
─────────────────────────────────────────────────────────────

Install Gunicorn:
pip install gunicorn

Run Production:
gunicorn -w 4 -b 0.0.0.0:5000 app:app

Or with Waitress (Windows):
pip install waitress
waitress-serve --port=5000 app:app

Or Deploy to Cloud:
→ Heroku: heroku create <app>
→ AWS EC2: Setup and run
→ DigitalOcean: SSH and deploy


📞 QUICK HELP:
─────────────────────────────────────────────────────────────

Documentation:
→ INDIA_TRAVEL_SETUP.md - Setup guide
→ PLATFORM_COMPLETE.md - Full overview
→ API_SETUP_GUIDE.md - API details

Files to Check:
→ app.py - Backend logic
→ india_travel_db.py - Database
→ js/india-sdk.js - Frontend SDK
→ travel-dashboard.html - UI

Common Tasks:
→ "How to add hotel?" - Edit india_travel_db.py
→ "How to change price?" - Edit database
→ "How to deploy?" - Use gunicorn/waitress
→ "How to test API?" - Use Postman


✅ FEATURE CHECKLIST:
─────────────────────────────────────────────────────────────

Core Features:
[✓] User Registration & Login
[✓] Hotel Search & Booking
[✓] Restaurant Search & Reservation
[✓] Attraction Search & Tickets
[✓] Real-time Deals
[✓] Weather Information
[✓] Trending Destinations
[✓] User Profile Management
[✓] Booking History
[✓] JWT Authentication

Database:
[✓] 25 Hotels with real data
[✓] 24 Restaurants with real data
[✓] 24 Attractions with real data
[✓] 8 Major Cities
[✓] User management
[✓] Booking management

UI/UX:
[✓] Responsive Dashboard
[✓] Search Interface
[✓] Booking Forms
[✓] Deal Display
[✓] Mobile Friendly
[✓] Modern Design
[✓] Smooth Animations


🎯 NEXT ACTIONS:
─────────────────────────────────────────────────────────────

TODAY:
1. Run server: python app.py
2. Test in browser: http://127.0.0.1:5000
3. Register account
4. Make test bookings

THIS WEEK:
5. Customize with your data
6. Test all features
7. Check mobile responsiveness
8. Review code

THIS MONTH:
9. Add payment gateway (Razorpay)
10. Deploy to production
11. Setup monitoring
12. Gather user feedback

FUTURE:
13. Add more features
14. Scale infrastructure
15. Mobile app
16. International expansion


═══════════════════════════════════════════════════════════

Questions? Check INDIA_TRAVEL_SETUP.md for detailed guide!

Ready to start? → python app.py

═══════════════════════════════════════════════════════════
