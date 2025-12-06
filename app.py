from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
from india_travel_db import IndiaTravelDatabase
from datetime import datetime, timedelta
import jwt
import os
from functools import wraps
import json

app = Flask(__name__, static_folder='static', template_folder='.')
CORS(app)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')

# Database instance
db = IndiaTravelDatabase('india_travel.db')

# JWT Configuration
JWT_SECRET = os.environ.get('JWT_SECRET', 'jwt-secret-key')
JWT_EXPIRY = 86400 * 7  # 7 days

# Authentication decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'success': False, 'message': 'Token required'}), 401
        
        try:
            token = token.replace('Bearer ', '')
            payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
            request.user_id = payload['user_id']
        except:
            return jsonify({'success': False, 'message': 'Invalid token'}), 401
        
        return f(*args, **kwargs)
    return decorated

# ==================== AUTH ROUTES ====================

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Register new user"""
    data = request.get_json()
    
    if not all(k in data for k in ['email', 'password', 'name']):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    result = db.register_user(
        name=data['name'],
        email=data['email'],
        password=data['password']
    )
    
    return jsonify(result), 200 if result['success'] else 400

@app.route('/api/auth/login', methods=['POST'])
def login():
    """User login"""
    data = request.get_json()
    
    if not all(k in data for k in ['email', 'password']):
        return jsonify({'success': False, 'message': 'Missing credentials'}), 400
    
    user = db.login_user(data['email'], data['password'])
    
    if user:
        token = jwt.encode({
            'user_id': user['id'],
            'email': user['email'],
            'exp': datetime.utcnow().timestamp() + JWT_EXPIRY
        }, JWT_SECRET, algorithm='HS256')
        
        return jsonify({
            'success': True,
            'token': token,
            'user': {
                'id': user['id'],
                'name': user['name'],
                'email': user['email']
            }
        }), 200
    
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

# ==================== SEARCH & DISCOVERY ROUTES ====================

@app.route('/api/hotels/<city>', methods=['GET'])
def get_hotels(city):
    """Get all hotels in a city"""
    hotels = db.search_hotels(city=city)
    return jsonify({
        'success': True,
        'city': city,
        'hotels': hotels,
        'count': len(hotels)
    }), 200

@app.route('/api/attractions/<city>', methods=['GET'])
def get_attractions(city):
    """Get all attractions in a city"""
    attractions = db.search_attractions(city=city)
    return jsonify({
        'success': True,
        'city': city,
        'attractions': attractions,
        'count': len(attractions)
    }), 200

@app.route('/api/restaurants/<city>', methods=['GET'])
def get_restaurants(city):
    """Get all restaurants in a city"""
    restaurants = db.search_restaurants(city=city)
    return jsonify({
        'success': True,
        'city': city,
        'restaurants': restaurants,
        'count': len(restaurants)
    }), 200

@app.route('/api/search', methods=['GET'])
def search():
    """Search across all entities"""
    query = request.args.get('q', '').lower()
    city = request.args.get('city', '')
    entity_type = request.args.get('type', 'all')  # all, hotel, restaurant, attraction
    
    results = {
        'query': query,
        'hotels': [],
        'restaurants': [],
        'attractions': []
    }
    
    if entity_type in ['all', 'hotel']:
        hotels = db.search_hotels(city=city)
        results['hotels'] = [h for h in hotels if query.lower() in h['name'].lower()] if query else hotels
    
    if entity_type in ['all', 'restaurant']:
        restaurants = db.search_restaurants(city=city)
        results['restaurants'] = [r for r in restaurants if query.lower() in r['name'].lower()] if query else restaurants
    
    if entity_type in ['all', 'attraction']:
        attractions = db.search_attractions(city=city)
        results['attractions'] = [a for a in attractions if query.lower() in a['name'].lower()] if query else attractions
    
    return jsonify({
        'success': True,
        'results': results
    }), 200

# ==================== BOOKING ROUTES ====================

@app.route('/api/bookings/hotel', methods=['POST'])
@token_required
def book_hotel():
    """Create hotel booking"""
    data = request.get_json()
    
    required_fields = ['hotel_id', 'check_in_date', 'check_out_date', 'num_guests']
    if not all(k in data for k in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    result = db.book_hotel(
        user_id=request.user_id,
        hotel_id=data['hotel_id'],
        check_in=data['check_in_date'],
        check_out=data['check_out_date'],
        num_guests=data['num_guests'],
        total_price=data.get('total_price', 0)
    )
    
    return jsonify(result), 200 if result['success'] else 400

@app.route('/api/bookings/restaurant', methods=['POST'])
@token_required
def book_restaurant():
    """Create restaurant reservation"""
    data = request.get_json()
    
    required_fields = ['restaurant_id', 'booking_date', 'booking_time', 'num_guests']
    if not all(k in data for k in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    result = db.book_restaurant(
        user_id=request.user_id,
        restaurant_id=data['restaurant_id'],
        booking_date=data['booking_date'],
        booking_time=data['booking_time'],
        num_guests=data['num_guests'],
        total_price=data.get('total_price', 0)
    )
    
    return jsonify(result), 200 if result['success'] else 400

@app.route('/api/bookings/attraction', methods=['POST'])
@token_required
def book_attraction():
    """Create attraction ticket"""
    data = request.get_json()
    
    required_fields = ['attraction_id', 'visit_date', 'num_adults']
    if not all(k in data for k in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    result = db.book_attraction(
        user_id=request.user_id,
        attraction_id=data['attraction_id'],
        visit_date=data['visit_date'],
        num_adults=data['num_adults'],
        num_children=data.get('num_children', 0),
        total_price=data.get('total_price', 0)
    )
    
    return jsonify(result), 200 if result['success'] else 400

# ==================== CITIES & METADATA ROUTES ====================

@app.route('/api/cities', methods=['GET'])
def get_cities():
    """Get list of major Indian cities"""
    cities = [
        {'name': 'Delhi', 'state': 'Delhi', 'description': 'Capital city with historical monuments', 'image': 'images/delhi.jpg'},
        {'name': 'Mumbai', 'state': 'Maharashtra', 'description': 'Bollywood hub with beaches', 'image': 'images/mumbai.jpg'},
        {'name': 'Jaipur', 'state': 'Rajasthan', 'description': 'Pink City with royal heritage', 'image': 'images/jaipur.jpg'},
        {'name': 'Goa', 'state': 'Goa', 'description': 'Beach destination with water sports', 'image': 'images/goa.jpg'},
        {'name': 'Agra', 'state': 'Uttar Pradesh', 'description': 'Home to the iconic Taj Mahal', 'image': 'images/agra.jpg'},
        {'name': 'Bangalore', 'state': 'Karnataka', 'description': 'Tech city with gardens and nightlife', 'image': 'images/bangalore.jpg'},
        {'name': 'Kolkata', 'state': 'West Bengal', 'description': 'Cultural capital with literary heritage', 'image': 'images/kolkata.jpg'},
        {'name': 'Hyderabad', 'state': 'Telangana', 'description': 'IT hub with old city charm', 'image': 'images/hyderabad.jpg'},
    ]
    
    return jsonify({
        'success': True,
        'cities': cities,
        'count': len(cities)
    }), 200

@app.route('/api/states', methods=['GET'])
def get_states():
    """Get list of Indian states"""
    states = [
        'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
        'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand',
        'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur',
        'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
        'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura',
        'Uttar Pradesh', 'Uttarakhand', 'West Bengal'
    ]
    
    return jsonify({
        'success': True,
        'states': states,
        'count': len(states)
    }), 200

# ==================== REAL-TIME ROUTES ====================

@app.route('/api/deals/today', methods=['GET'])
def get_today_deals():
    """Get today's special deals"""
    deals = [
        {
            'id': 1,
            'title': '30% Off Hotels in Delhi',
            'description': 'Book hotels in Delhi and get 30% discount',
            'discount': 30,
            'city': 'Delhi',
            'valid_until': (datetime.now() + timedelta(days=7)).isoformat(),
            'type': 'hotel'
        },
        {
            'id': 2,
            'title': 'Free Welcome Drink at Mumbai Restaurants',
            'description': 'Get free welcome drink at selected restaurants',
            'discount': 0,
            'city': 'Mumbai',
            'valid_until': (datetime.now() + timedelta(days=5)).isoformat(),
            'type': 'restaurant'
        },
        {
            'id': 3,
            'title': 'Attraction Bundle - Save More',
            'description': 'Book 3+ attractions and save 20%',
            'discount': 20,
            'city': 'Jaipur',
            'valid_until': (datetime.now() + timedelta(days=10)).isoformat(),
            'type': 'attraction'
        }
    ]
    
    return jsonify({
        'success': True,
        'deals': deals
    }), 200

@app.route('/api/trending', methods=['GET'])
def get_trending():
    """Get trending destinations and bookings"""
    trending = {
        'destinations': [
            {'name': 'Taj Mahal, Agra', 'bookings_count': 4500, 'trend': 'up'},
            {'name': 'Goa Beaches', 'bookings_count': 3800, 'trend': 'up'},
            {'name': 'Jaipur City Palace', 'bookings_count': 2900, 'trend': 'stable'},
            {'name': 'Mumbai Gateway', 'bookings_count': 2200, 'trend': 'down'}
        ],
        'restaurants': [
            {'name': 'Indian Accent, Delhi', 'bookings_count': 1200, 'rating': 4.8},
            {'name': 'Mahesh Lunch Home, Mumbai', 'bookings_count': 980, 'rating': 4.7},
            {'name': 'Niros, Jaipur', 'bookings_count': 750, 'rating': 4.5}
        ],
        'hotels': [
            {'name': 'Taj Mahal Hotel', 'bookings_count': 1500, 'occupancy': '95%'},
            {'name': 'Rambagh Palace', 'bookings_count': 1200, 'occupancy': '88%'},
            {'name': 'The Leela Palace Delhi', 'bookings_count': 1100, 'occupancy': '92%'}
        ]
    }
    
    return jsonify({
        'success': True,
        'trending': trending
    }), 200

@app.route('/api/weather/<city>', methods=['GET'])
def get_weather(city):
    """Get weather information for a city"""
    weather_data = {
        'Delhi': {'temp': 28, 'condition': 'Partly Cloudy', 'humidity': 55},
        'Mumbai': {'temp': 32, 'condition': 'Sunny', 'humidity': 70},
        'Jaipur': {'temp': 35, 'condition': 'Hot & Sunny', 'humidity': 30},
        'Goa': {'temp': 31, 'condition': 'Partly Cloudy', 'humidity': 85},
        'Agra': {'temp': 30, 'condition': 'Sunny', 'humidity': 45}
    }
    
    weather = weather_data.get(city, {'temp': 28, 'condition': 'Not available', 'humidity': 0})
    
    return jsonify({
        'success': True,
        'city': city,
        'weather': weather
    }), 200

# ==================== STATIC FILE ROUTES ====================

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/tripplanner')
def tripplanner():
    return render_template('tripplanner.html')

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'message': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
