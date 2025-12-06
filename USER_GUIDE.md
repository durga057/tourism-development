# Sanchari Dashboard - Quick Start Guide

## Login & Access

1. Go to `http://127.0.0.1:5000/login`
2. Login with your credentials
3. You'll be redirected to the dashboard

## Dashboard Layout

### Left Sidebar Navigation
- **Home**: Dashboard overview and featured destinations
- **Map & Explore**: Interactive map of India
- **Hotels & Stays**: Browse accommodations
- **Tourist Spots**: View attractions and museums
- **My Itinerary**: Plan your trip day-by-day
- **My Bookings**: View confirmed bookings
- **Budget Tracker**: Track travel expenses
- **Trip Planner** ⭐ (NEW - AI Location-Based)
- **Safety Alerts**: Travel safety information
- **Translator**: Multi-language translator
- **Profile**: User profile and settings

### Top Navigation Bar
- Search bar (search destinations, hotels, attractions)
- Notification bell
- Chatbot toggle button
- User profile dropdown

## AI Trip Planner (NEW Feature)

### What It Does
Automatically discovers nearby places based on your real GPS location:
- 🏨 Hotels & Accommodations
- 🍽️ Restaurants & Dining
- 🏛️ Attractions & Museums
- 🌳 Parks & Activities

### How to Use

1. Click **"Trip Planner"** in the sidebar
2. Browser will ask for location permission → **Click "Allow"**
3. Wait for location to load (blue marker on map)
4. Watch as 4 sections populate with nearby places:
   - Location status shows: "Location: LAT, LNG" in green
   - Map displays user location (blue) and places (colored markers)
   - Cards show place names, ratings, and distances

### What Each Card Shows
- **Place Icon & Name**: Visual indicator and place title
- **Rating**: Star rating (4.0-4.9)
- **Distance**: How far away in kilometers
- **Directions Button**: Opens Google Maps
- **Save Button**: Saves place to your list

### Location Denied?
If you don't allow location access:
- Shows example places from sample data
- You can click "Refresh Location" to try again
- Map still works but won't be centered on you

### Card Types (Color-Coded)

| Category | Color | Icon |
|----------|-------|------|
| Hotels | Purple | 🏨 |
| Restaurants | Pink | 🍽️ |
| Attractions | Cyan | 🏛️ |
| Activities | Green | 🌳 |

## Other Features

### Budget Tracker
1. Navigate to **Budget Tracker** section
2. Enter expense details:
   - Description (e.g., "Hotel for 2 nights")
   - Amount in USD
   - Category (Accommodation, Food, Transport, etc.)
3. Click "Add Expense" to track spending

### Translator
1. Go to **Translator** section
2. Select "From" and "To" languages
3. Enter text to translate
4. Click "Translate"
5. Use common phrases section for quick reference

### Safety Alerts
- View real-time safety information
- Weather alerts
- Road closures
- Travel advisories
- Safety tips for travelers

### Map & Explore
- Full-screen interactive map
- Your location button
- Offline mode information
- Tourist spots and hotels marked

## Tips & Tricks

### For Best Experience
- ✓ Allow location access (gives real nearby places)
- ✓ Use on mobile for portable access
- ✓ Keep browser updated for full feature support
- ✓ Check mobile data while exploring

### Saving Places
- Saved places are stored locally in browser
- Clearing browser data will remove saved places
- Export saved places by taking screenshots

### Using Directions
- Clicking "Directions" opens Google Maps
- Shows route from your location to the place
- Works with all navigation apps on your device

### Budget Tracking
- Monthly breakdown of expenses
- Filter by category
- Visual budget progress
- Compare against planned budget

## Troubleshooting

### Location Not Working?
1. Check browser geolocation settings
2. Site must be HTTPS or localhost (done ✓)
3. Allow location permission when asked
4. Try "Refresh Location" button
5. Close and reopen the app

### API Data Not Loading?
1. Check internet connection
2. May take 5-10 seconds for data
3. Fallback examples show if API fails
4. Refresh the page to retry

### Maps Not Displaying?
1. Check browser console (F12) for errors
2. Ensure JavaScript is enabled
3. Try different browser
4. Clear browser cache and cookies

### Saved Places Not Working?
1. Check if browser allows localStorage
2. Private/Incognito mode doesn't save data
3. Check browser storage quota
4. Try normal browsing mode

## Data Storage

### Saved Places
- Stored in browser's localStorage
- Persists between sessions
- Cleared when cache is cleared
- Format: JSON array of places

### User Session
- Stored in localStorage as user object
- JWT token for API authentication
- Auto-logout if token expires
- Logout button available in sidebar

## API Information

### Data Sources
- **Hotels, Restaurants, Attractions, Activities**: OpenStreetMap/Overpass API
- **Maps**: Leaflet.js with OpenStreetMap tiles
- **Geolocation**: Browser native Geolocation API
- **Directions**: Google Maps integration

### Search Radius
- Searches within ~5km of your location
- Displays 6 closest places per category
- Automatically sorted by distance

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Click Place Card | View more details |
| Click "Directions" | Open in Google Maps |
| Click "Save" | Add to saved list |
| Sidebar Icons | Quick navigation |
| Search Bar | Search destinations |

## Mobile Experience

The app is fully responsive:
- Works on smartphones
- Optimized for touch
- Full-screen map option
- Simplified menus on small screens

## Browser Requirements

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge
- Minimum: ES6 JavaScript support

## Account Management

### Profile Section
- View/edit personal information
- Update travel preferences
- Change password
- Privacy settings
- Notification preferences

### Logout
- Click "Logout" button in sidebar
- Confirms before logging out
- Clears session data
- Redirects to login page

## Getting Help

### Error Messages
- Check browser console (F12 → Console tab)
- Look for specific error messages
- Screenshot errors for support
- Refresh page to retry

### Common Issues
- Location access: Check browser settings
- Slow loading: Wait 5-10 seconds, check connection
- No results: Try different area or refresh
- Map issues: Try different browser

## Updates & New Features

- Check sidebar for new sections
- Features updated regularly
- New destination data added
- Performance improvements ongoing

---

**Version**: 1.0
**Last Updated**: December 6, 2025
**Status**: Fully Functional ✓

Enjoy your travel planning with Sanchari! 🌍✈️
