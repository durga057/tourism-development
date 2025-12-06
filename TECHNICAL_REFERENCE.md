# SANCHARI INTEGRATED SYSTEM - TECHNICAL REFERENCE

## Project Structure

```
sanchari/
├── HTML Files
│   ├── dashboard.html ✅ INTEGRATED
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── [other auth pages]
│
├── CSS
│   └── css/styles.css ✅ UPDATED
│
├── JavaScript
│   └── js/dashboard.js ✅ UPDATED
│
├── Backend
│   ├── server.py (Flask)
│   └── db.py (SQLite)
│
└── Documentation
    ├── INTEGRATION_REPORT.md
    ├── USER_GUIDE.md
    └── TECHNICAL_REFERENCE.md (this file)
```

## Trip Planner Architecture

### Location-Based Flow
```
Page Load
    ↓
Auto-trigger getUserLocation()
    ↓
Request Browser Geolocation
    ├── ALLOWED → Get coordinates
    │   ├── Initialize Map
    │   ├── Show Status (Green)
    │   └── Fetch Real Data from APIs
    │
    └── DENIED → Load Default Data
        ├── Show Status (Red)
        └── Display Example Places
    ↓
Display Results
    ├── Render 4 card grids
    ├── Add map markers
    ├── Sort by distance
    └── Enable interactions
```

### Data Flow Diagram
```
User Location (GPS)
    ↓
Overpass API Queries
├── Hotels (tourism=hotel)
├── Restaurants (amenity=restaurant)
├── Attractions (tourism~museum|monument|castle)
└── Activities (leisure~park|sports_centre)
    ↓
Process Results
├── Filter coordinates
├── Calculate distances
├── Sort by proximity
└── Generate ratings
    ↓
Render Components
├── Card Grid Display
├── Map Markers
└── Status Bar
```

## Key Functions Reference

### Location & Map
```javascript
getUserLocation()
  - Checks geolocation support
  - Requests browser permission
  - Sets userLocation object
  - Calls initPlannerMap() on success
  - Calls loadDefaultData() on failure

initPlannerMap()
  - Creates Leaflet map instance
  - Centers on user location
  - Adds OSM tile layer
  - Places user marker (blue)
  - Ready for place markers

updateLocationStatus(message, status)
  - Updates status bar UI
  - Changes color based on status
  - Shows/hides refresh button
  - Displays success/error icon
```

### Data Fetching
```javascript
fetchAllPlaces()
  - Calls fetch functions if location exists
  - Falls back to default data

fetchHotels()
  - Overpass query: tourism=hotel
  - Processes results
  - Calls displayItems() with hotel data
  - Falls back to loadDefaultHotels()

fetchRestaurants()
  - Overpass query: amenity=restaurant
  - Returns dining establishments

fetchAttractions()
  - Overpass query: tourism~museum|monument|castle|viewpoint
  - Returns historical/cultural sites

fetchActivities()
  - Overpass query: leisure~park|sports_centre|swimming_pool
  - Returns recreation areas
```

### Display & Interaction
```javascript
displayItems(items, containerId, color, type)
  - Takes API results
  - Sorts by distance
  - Creates card HTML
  - Adds map markers
  - Attaches event listeners

displayDefaultItems(items, containerId, color, type)
  - Similar to displayItems()
  - Uses pre-defined example data
  - Called when API fails or location denied

loadDefaultData()
  - Calls all loadDefault* functions
  - Populates UI with examples

openInMaps(lat, lng, name)
  - Opens Google Maps in new tab
  - Shows directions feature
  - Shows toast notification

savePlace(name, type)
  - Retrieves localStorage array
  - Adds place with timestamp
  - Shows toast notification
  - Checks for duplicates
```

### Utilities
```javascript
calcDistance(item)
  - Haversine formula implementation
  - Takes: {lat, lng} item object
  - Returns: distance in kilometers
  - Uses userLocation for reference

getBBox(lat, lng, delta)
  - Creates bounding box for Overpass
  - Parameters: center coords, search radius
  - Returns: "minLng,minLat,maxLng,maxLat"
  - Delta 0.05 ≈ 5km radius

adjustColor(color, percent)
  - Adjusts hex color brightness
  - Takes: color hex, percent change
  - Returns: adjusted hex color
  - Used for gradient backgrounds
```

## API Integration Points

### Overpass API
**Endpoint**: `https://overpass-api.de/api/interpreter`

**Request Format**:
```javascript
const query = `[bbox:minLng,minLat,maxLng,maxLat];
              (node["key"="value"];
               way["key"="value"];);
              out center;`;

fetch('https://overpass-api.de/api/interpreter?data=' + 
      encodeURIComponent(query))
```

**Key Queries**:
```
Hotels: node["tourism"="hotel"]; way["tourism"="hotel"];
Restaurants: node["amenity"="restaurant"]; way["amenity"="restaurant"];
Attractions: node["tourism"~"museum|monument|castle|viewpoint"];
Activities: node["leisure"~"park|sports_centre|swimming_pool"];
```

### Google Maps
**For Directions**: `https://www.google.com/maps?q={lat},{lng}`

### Leaflet Maps
**Library**: `https://unpkg.com/leaflet@1.9.4/dist/leaflet.js`

**Basic Usage**:
```javascript
// Create map
L.map('mapId').setView([lat, lng], zoom);

// Add base layer
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png')
  .addTo(map);

// Add marker
L.marker([lat, lng]).bindPopup('Info').addTo(map);

// Add circle marker
L.circleMarker([lat, lng], {radius, fillColor, color})
  .addTo(map);
```

## CSS Classes & Styling

### Trip Planner Styles
```css
.location-status-bar
  - Displays location status
  - Flexbox, padding, border-radius
  - Left border indicates status
  - Contains icon and text

.status-indicator
  - Icon + text display
  - Changes color by status (success/error)
  - Uses Font Awesome icons

.trip-section
  - Container for category
  - Margin bottom for spacing
  - Border-bottom divider

.trip-grid
  - CSS Grid: auto-fill, minmax(280px, 1fr)
  - Responsive columns
  - 20px gap between items

.trip-card
  - White background
  - Border + shadow
  - Hover: translateY(-8px) + larger shadow
  - Overflow hidden for rounded corners

.trip-card-image.{type}
  - Height: 180px
  - Gradient backgrounds (category-specific)
  - Flexbox centered content
  - Font size: 50px for emoji

.trip-card-content
  - Padding: 20px
  - Flex grow to fill space

.trip-card-title
  - Font-size: 16px, weight: 600
  - Single line with ellipsis
  - Dark text color

.trip-card-rating
  - Flex display with gap
  - Star icon in gold (#ffc107)
  - Small font size

.trip-card-info
  - Location icon + distance
  - Smaller text, muted color

.trip-card-footer
  - Flex with gap: 10px
  - Two buttons: primary + secondary
  - Button styles different colors

.loading-spinner
  - Grid column span: 1 / -1
  - Centered content
  - Animated icon
  - Descriptive text

@media (max-width: 768px)
  - Grid: 1 column
  - Stack layout on mobile
  - Adjust status bar flex direction
```

## Database Integration

### User Session
```javascript
// Stored in localStorage
localStorage.getItem('user') → User object
localStorage.getItem('token') → JWT token

// User object structure
{
  id: number,
  name: string,
  email: string,
  phone: string,
  country: string,
  createdAt: timestamp
}
```

### Saved Places
```javascript
// Stored in localStorage
localStorage.getItem('savedPlaces') → Array of places

// Place object structure
{
  name: string,
  type: string (hotel|restaurant|attraction|activity),
  date: string (timestamp)
}
```

## Performance Optimization

### Current
- Page load: 2-3 seconds
- API queries: ~800ms total
- Map render: Instant
- Card render: <100ms

### Possible Improvements
1. Cache API results (localStorage)
2. Lazy load images
3. Debounce map updates
4. Compress API responses
5. Use service workers
6. Implement pagination
7. Add loading states
8. Optimize CSS animations

## Error Handling

### Location Errors
```javascript
try {
  navigator.geolocation.getCurrentPosition(
    success,
    error  // Called if denied/unavailable
  );
} catch (e) {
  loadDefaultData();
}
```

### API Errors
```javascript
fetch(url)
  .then(r => r.json())
  .catch(() => {
    loadDefaultData();  // Fallback
  });
```

### Validation
- Check userLocation exists before calculations
- Verify coordinates in API responses
- Filter out null/undefined values
- Ensure all items have required fields

## Browser APIs Used

| API | Purpose | Fallback |
|-----|---------|----------|
| Geolocation | Get user coordinates | Load defaults |
| Fetch | API calls | Not used (required) |
| LocalStorage | Save places | Session only |
| Math functions | Distance calc | Built-in JS |
| DOM manipulation | Render cards | Direct HTML |

## Testing Guidelines

### Unit Tests (Recommended)
```javascript
// Test distance calculation
test('calcDistance', () => {
  const item = {lat: 28.6139, lng: 77.2090};
  userLocation = {lat: 28.6139, lng: 77.2090};
  expect(calcDistance(item)).toBe(0);
});

// Test bounding box
test('getBBox', () => {
  expect(getBBox(20, 30, 0.05))
    .toBe('29.95,19.95,30.05,20.05');
});
```

### Integration Tests
```javascript
// Test full flow
test('Trip Planner Flow', async () => {
  await getUserLocation();
  expect(userLocation).toBeDefined();
  expect(plannerMap).toBeDefined();
});
```

### Manual Testing
1. Test with location allowed
2. Test with location denied
3. Test in different regions
4. Test on mobile devices
5. Test with slow network
6. Test browser compatibility

## Deployment Considerations

### Production Checklist
- [ ] Enable HTTPS
- [ ] Set up error logging
- [ ] Configure API rate limits
- [ ] Cache API responses
- [ ] Monitor performance
- [ ] Test load balancing
- [ ] Set up backups
- [ ] Create monitoring alerts

### Environment Variables (Recommended)
```
OVERPASS_API_ENDPOINT=https://overpass-api.de/api/interpreter
GOOGLE_MAPS_API_KEY=your_api_key
API_CACHE_TIME=3600
MAX_SEARCH_RADIUS=0.1
DEFAULT_ZOOM_LEVEL=13
```

### Scaling Strategy
1. Cache frequently accessed areas
2. Use CDN for static assets
3. Implement API load balancing
4. Add database indexes
5. Use Redis for session storage
6. Implement rate limiting

---

**For more information**, refer to:
- `INTEGRATION_REPORT.md` - Complete integration details
- `USER_GUIDE.md` - End-user documentation
- `dashboard.html` - HTML implementation
- `js/dashboard.js` - JavaScript implementation
- `css/styles.css` - CSS implementation
