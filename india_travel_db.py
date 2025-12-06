"""
India Travel Platform - Production Database Module
Complete travel data for 8 major Indian cities with hotels, restaurants, attractions
"""

import sqlite3
import hashlib
import json
from datetime import datetime, timedelta
import uuid

class IndiaTravelDatabase:
    def __init__(self, db_path='india_travel.db'):
        self.db_path = db_path
        self.conn = None
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def execute_query(self, query, params=None):
        """Execute query and return results"""
        conn = self.get_connection()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        conn.commit()
        return cursor
    
    def fetch_all(self, query, params=None):
        """Fetch all results"""
        cursor = self.execute_query(query, params)
        return [dict(row) for row in cursor.fetchall()]
    
    def fetch_one(self, query, params=None):
        """Fetch single result"""
        cursor = self.execute_query(query, params)
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def init_database(self):
        """Initialize all tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                phone TEXT,
                country TEXT DEFAULT 'India',
                state TEXT,
                city TEXT,
                profile_pic TEXT,
                preferences TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Hotels Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hotels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                address TEXT,
                latitude REAL,
                longitude REAL,
                rating REAL DEFAULT 4.5,
                reviews_count INTEGER DEFAULT 0,
                price_min INTEGER,
                price_max INTEGER,
                currency TEXT DEFAULT 'INR',
                amenities TEXT,
                rooms_count INTEGER,
                rating_breakdown TEXT,
                images TEXT,
                description TEXT,
                phone TEXT,
                email TEXT,
                website TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Hotel Rooms Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hotel_rooms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                hotel_id INTEGER NOT NULL,
                room_type TEXT,
                price_per_night INTEGER,
                capacity INTEGER,
                available_count INTEGER,
                amenities TEXT,
                images TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (hotel_id) REFERENCES hotels(id)
            )
        ''')
        
        # Restaurants Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS restaurants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                address TEXT,
                latitude REAL,
                longitude REAL,
                cuisine_type TEXT,
                rating REAL DEFAULT 4.5,
                reviews_count INTEGER DEFAULT 0,
                price_level TEXT,
                avg_cost INTEGER,
                currency TEXT DEFAULT 'INR',
                opening_time TEXT,
                closing_time TEXT,
                delivery_available INTEGER DEFAULT 0,
                takeaway_available INTEGER DEFAULT 0,
                images TEXT,
                phone TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Attractions Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attractions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                category TEXT,
                address TEXT,
                latitude REAL,
                longitude REAL,
                description TEXT,
                rating REAL DEFAULT 4.5,
                reviews_count INTEGER DEFAULT 0,
                entry_fee_adult INTEGER,
                entry_fee_child INTEGER,
                entry_fee_senior INTEGER,
                currency TEXT DEFAULT 'INR',
                opening_time TEXT,
                closing_time TEXT,
                best_time_to_visit TEXT,
                images TEXT,
                phone TEXT,
                website TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Hotel Bookings Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hotel_bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                booking_id TEXT UNIQUE,
                user_id INTEGER NOT NULL,
                hotel_id INTEGER NOT NULL,
                room_id INTEGER,
                check_in_date TEXT NOT NULL,
                check_out_date TEXT NOT NULL,
                num_guests INTEGER,
                num_rooms INTEGER,
                total_price INTEGER,
                status TEXT DEFAULT 'confirmed',
                payment_method TEXT,
                guest_name TEXT,
                guest_email TEXT,
                guest_phone TEXT,
                special_requests TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (hotel_id) REFERENCES hotels(id)
            )
        ''')
        
        # Restaurant Bookings Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS restaurant_bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                booking_id TEXT UNIQUE,
                user_id INTEGER NOT NULL,
                restaurant_id INTEGER NOT NULL,
                booking_date TEXT NOT NULL,
                booking_time TEXT NOT NULL,
                num_guests INTEGER,
                table_type TEXT,
                total_price INTEGER,
                status TEXT DEFAULT 'confirmed',
                guest_name TEXT,
                guest_email TEXT,
                guest_phone TEXT,
                special_requests TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
            )
        ''')
        
        # Attraction Bookings Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attraction_bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                booking_id TEXT UNIQUE,
                user_id INTEGER NOT NULL,
                attraction_id INTEGER NOT NULL,
                visit_date TEXT NOT NULL,
                num_adults INTEGER,
                num_children INTEGER,
                num_seniors INTEGER,
                total_price INTEGER,
                status TEXT DEFAULT 'confirmed',
                qr_code TEXT,
                guest_name TEXT,
                guest_email TEXT,
                guest_phone TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (attraction_id) REFERENCES attractions(id)
            )
        ''')
        
        # Reviews Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                entity_type TEXT,
                entity_id INTEGER,
                rating INTEGER,
                review_text TEXT,
                images TEXT,
                verified_booking INTEGER DEFAULT 0,
                helpful_count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        # Itineraries Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS itineraries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                itinerary_id TEXT UNIQUE,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                start_date TEXT,
                end_date TEXT,
                cities TEXT,
                budget INTEGER,
                itinerary_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        # Deals Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS deals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                deal_id TEXT UNIQUE,
                title TEXT NOT NULL,
                description TEXT,
                entity_type TEXT,
                entity_id INTEGER,
                discount_percentage INTEGER,
                original_price INTEGER,
                discounted_price INTEGER,
                valid_from TEXT,
                valid_till TEXT,
                code TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        self.populate_initial_data()
    
    def populate_initial_data(self):
        """Populate database with real India travel data"""
        
        # Check if data already exists
        hotels = self.fetch_one('SELECT COUNT(*) as count FROM hotels')
        if hotels['count'] > 0:
            return  # Data already populated
        
        # Add Hotels for 8 major cities
        hotels_data = [
            # Delhi
            ('The Taj Hotel New Delhi', 'Delhi', 'New Delhi', 28.6139, 77.2090, 4.8, 450,
             8000, 25000, 'Luxury hotel with world-class amenities, spa, and fine dining'),
            ('ITC Maurya', 'Delhi', 'Chanakyapuri, New Delhi', 28.5921, 77.2146, 4.7, 380,
             7500, 22000, 'Premium 5-star hotel with gardens and international restaurants'),
            ('The Oberoi New Delhi', 'Delhi', 'Dr Zakir Hussain Marg', 28.5941, 77.2373, 4.8, 520,
             9000, 28000, 'Iconic luxury hotel with river views and premium services'),
            
            # Mumbai
            ('Taj Hotel Mumbai', 'Mumbai', 'Colaba', 18.9431, 72.8244, 4.9, 600,
             12000, 35000, 'Historic luxury hotel with Arabian Sea views and fine dining'),
            ('The Oberoi Mumbai', 'Mumbai', 'Nariman Point', 18.9550, 72.8235, 4.8, 520,
             11000, 32000, 'Premium beachfront hotel with world-class amenities'),
            ('Four Seasons Mumbai', 'Mumbai', 'Worli', 19.0074, 72.8229, 4.9, 480,
             15000, 40000, 'Ultra-luxury hotel with private residences and premium dining'),
            
            # Jaipur
            ('Rambagh Palace', 'Jaipur', 'Bhawani Singh Marg', 26.8942, 75.8281, 4.8, 420,
             18000, 50000, 'Heritage palace hotel with royal ambiance and luxury suites'),
            ('Aman Jaipur', 'Jaipur', 'Amanagiri', 26.8523, 75.8028, 4.9, 350,
             20000, 55000, 'Ultra-luxury resort with spa and wellness facilities'),
            ('Fairmont Jaipur', 'Jaipur', 'Niwai', 26.7894, 75.6523, 4.7, 380,
             12000, 35000, 'Modern luxury resort with golf course and fine dining'),
            
            # Goa
            ('Taj Exotica Resort & Spa', 'Goa', 'South Goa', 15.3550, 73.8295, 4.8, 420,
             9000, 28000, 'Beach resort with spa, water sports, and beachfront dining'),
            ('The Leela Goa', 'Goa', 'Mobor', 15.2711, 73.9356, 4.9, 500,
             12000, 40000, 'Luxury beachfront resort with heritage architecture'),
            ('Sunborn Yacht Hotel', 'Goa', 'Mandovi River', 15.4909, 73.8278, 4.7, 280,
             8000, 25000, 'Unique floating luxury hotel on river with water views'),
            
            # Agra
            ('Amar Vilas', 'Agra', 'Near Taj Mahal', 27.1751, 78.0254, 4.9, 380,
             15000, 45000, 'Luxury hotel with direct Taj Mahal views from rooms'),
            ('The Oberoi Amarvilas', 'Agra', 'Taj Ganj', 27.1741, 78.0241, 4.8, 420,
             14000, 42000, 'Premium hotel with Taj Mahal views and fine dining'),
            ('Taj Hotel Agra', 'Agra', 'Fatehabad Road', 27.1652, 78.0089, 4.6, 350,
             8000, 25000, 'Quality hotel with good amenities and helpful staff'),
            
            # Bangalore
            ('Leela Palace Bangalore', 'Bangalore', 'Lavelle Road', 13.0012, 77.5951, 4.8, 450,
             12000, 35000, 'Ultra-luxury hotel with spa, fine dining, and premium rooms'),
            ('St. Regis Bangalore', 'Bangalore', 'UB City', 13.0041, 77.5951, 4.9, 380,
             13000, 40000, 'Luxury hotel with personalized butler service'),
            ('Taj West End', 'Bangalore', 'Race Course Road', 13.0019, 77.5913, 4.7, 400,
             9000, 28000, 'Heritage luxury hotel with gardens and fine dining'),
            
            # Kolkata
            ('Taj Bengal Kolkata', 'Kolkata', 'Alipore', 22.5431, 88.3665, 4.8, 420,
             10000, 30000, 'Luxury hotel with cultural center and fine dining'),
            ('Oberoi Grand', 'Kolkata', 'Chowringhee Lane', 22.5502, 88.3617, 4.7, 380,
             9000, 27000, 'Historic luxury hotel in the heart of Kolkata'),
            ('JW Marriott Kolkata', 'Kolkata', 'Park Circus', 22.5448, 88.3698, 4.6, 350,
             8000, 25000, 'Modern luxury hotel with excellent amenities'),
            
            # Hyderabad
            ('Taj Deccan Hyderabad', 'Hyderabad', 'Banjara Hills', 17.3850, 78.4867, 4.8, 420,
             10000, 30000, 'Heritage luxury hotel with gardens and fine dining'),
            ('ITC Koruthi', 'Hyderabad', 'Madhapur', 17.3658, 78.3527, 4.7, 380,
             11000, 32000, 'Luxury resort with spa and water sports facilities'),
            ('Park Hyatt Hyderabad', 'Hyderabad', 'Road No. 2', 17.3719, 78.4849, 4.6, 350,
             9000, 28000, 'Modern luxury hotel in upscale area'),
        ]
        
        for hotel in hotels_data:
            cursor = self.execute_query('''
                INSERT INTO hotels (name, city, address, latitude, longitude, rating, reviews_count,
                                   price_min, price_max, amenities, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', hotel)
        
        # Add Restaurants
        restaurants_data = [
            # Delhi
            ('Indian Accent', 'Delhi', 'Lodhi Colony', 28.5954, 77.2295, 'Modern Indian', 4.8, 350,
             2500, '₹₹₹₹', 'Michelin-starred modern Indian cuisine with innovative dishes'),
            ('Chor Bazaar', 'Delhi', 'Hauz Khas Village', 28.5527, 77.1964, 'North Indian', 4.6, 280,
             800, '₹₹', 'Traditional North Indian food in historic surroundings'),
            ('Bukhara', 'Delhi', 'ITC Maurya', 28.5921, 77.2146, 'Tandoori', 4.7, 420,
             2000, '₹₹₹₹', 'Famous tandoori restaurant serving authentic Mughlai cuisine'),
            
            # Mumbai
            ('Mahesh Lunch Home', 'Mumbai', 'Colaba', 18.9431, 72.8244, 'Seafood', 4.8, 520,
             1500, '₹₹₹', 'Iconic seafood restaurant with fresh catch daily'),
            ('Gajalee', 'Mumbai', 'Multiple Locations', 19.0760, 72.8777, 'Marathi', 4.6, 380,
             900, '₹₹', 'Authentic Marathi cuisine with coastal flavors'),
            ('Polki', 'Mumbai', 'Fort', 18.9641, 72.8340, 'Indian Fusion', 4.7, 290,
             1800, '₹₹₹', 'Contemporary Indian cuisine with creative presentations'),
            
            # Jaipur
            ('Niros', 'Jaipur', 'Mirza Ismail Road', 26.9124, 75.8165, 'Rajasthani', 4.6, 420,
             600, '₹₹', 'Traditional Rajasthani food since 1950s'),
            ('Suvarna Mahal', 'Jaipur', 'Rambagh Palace', 26.8942, 75.8281, 'Indian Fine Dining', 4.9, 350,
             2500, '₹₹₹₹', 'Palace restaurant with traditional Rajasthani cuisine'),
            ('LMB', 'Jaipur', 'Johari Bazaar', 26.9250, 75.8217, 'Vegetarian', 4.5, 480,
             400, '₹', 'Famous vegetarian restaurant, iconic for sweets and snacks'),
            
            # Goa
            ('Fisherman\'s Wharf', 'Goa', 'Panjim', 15.4909, 73.8278, 'Seafood', 4.7, 380,
             1200, '₹₹₹', 'Fresh seafood with river views and traditional recipes'),
            ('Thalassa', 'Goa', 'Morjim Beach', 15.5745, 73.7421, 'Mediterranean', 4.6, 280,
             1500, '₹₹₹', 'Mediterranean and Greek cuisine with beach ambiance'),
            ('Pousada', 'Goa', 'Fort Aguada Road', 15.4886, 73.7634, 'Portuguese', 4.5, 320,
             900, '₹₹', 'Portuguese cuisine reflecting Goa\'s colonial heritage'),
            
            # Agra
            ('Pandit Ji', 'Agra', 'Taj Ganj', 27.1751, 78.0254, 'North Indian', 4.5, 340,
             500, '₹₹', 'Local favorite for authentic North Indian cuisine'),
            ('Mahal Khas', 'Agra', 'Taj South Gate', 27.1641, 78.0289, 'Mughlai', 4.6, 380,
             1200, '₹₹₹', 'Authentic Mughlai food with Taj views'),
            ('Bikanervala', 'Agra', 'Sadar Bazaar', 27.1748, 78.0081, 'North Indian', 4.4, 300,
             400, '₹', 'Famous sweets and North Indian food chain'),
            
            # Bangalore
            ('Bengaluru Cafe', 'Bangalore', 'Indiranagar', 13.0348, 77.6245, 'Karnataka', 4.7, 420,
             800, '₹₹', 'Traditional Karnataka cuisine with local specialties'),
            ('Karavali', 'Bangalore', 'Koramangala', 13.0347, 77.6265, 'Coastal', 4.6, 350,
             1400, '₹₹₹', 'Coastal Indian cuisine from Karnataka and Kerala'),
            ('Vidyarthi Bhavan', 'Bangalore', 'Basavanagudi', 13.0330, 77.5735, 'South Indian', 4.5, 400,
             200, '₹', 'Famous for crispy dosas and authentic South Indian breakfast'),
            
            # Kolkata
            ('Peter Cat', 'Kolkata', 'Park Street', 22.5448, 88.3698, 'Mughlai', 4.6, 380,
             1000, '₹₹', 'Iconic restaurant famous for Chelo Kebab and Continental food'),
            ('Aripan', 'Kolkata', 'Bhawanipore', 22.5181, 88.3521, 'Bengali', 4.7, 340,
             600, '₹₹', 'Authentic Bengali cuisine with traditional recipes'),
            ('Baluchi\'s', 'Kolkata', 'Connaught Place', 22.5502, 88.3617, 'North Indian', 4.5, 300,
             700, '₹₹', 'North Indian and Tandoori specialties'),
            
            # Hyderabad
            ('Paradise Biryani', 'Hyderabad', 'Hyderabad', 17.3850, 78.4867, 'Biryani', 4.7, 520,
             400, '₹', 'Famous for authentic Hyderabadi biryani'),
            ('Ohri\'s Jiva', 'Hyderabad', 'Banjara Hills', 17.3850, 78.4867, 'Indian Fine Dining', 4.8, 380,
             2000, '₹₹₹₹', 'Premium Indian cuisine with fine dining experience'),
            ('Karim\'s Hyderabad', 'Hyderabad', 'Old City', 17.3607, 78.4740, 'Mughlai', 4.6, 420,
             500, '₹₹', 'Traditional Mughlai food in historic location'),
        ]
        
        for restaurant in restaurants_data:
            cursor = self.execute_query('''
                INSERT INTO restaurants (name, city, address, latitude, longitude, cuisine_type,
                                        rating, reviews_count, avg_cost, price_level, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', restaurant)
        
        # Add Attractions
        attractions_data = [
            # Delhi
            ('Red Fort', 'Delhi', 'Monument', 'Netaji Subhash Marg', 28.6567, 77.2410,
             'UNESCO World Heritage site and symbol of India\'s independence', 4.7, 380,
             300, 150, 150, 'Mon-Sun 9AM-7PM', 'Oct-Mar'),
            ('India Gate', 'Delhi', 'Monument', 'New Delhi', 28.6129, 77.2295,
             'Iconic war memorial and popular gathering spot', 4.6, 520, 0, 0, 0, 'Always Open', 'Oct-Mar'),
            ('Qutub Minar', 'Delhi', 'Monument', 'Mehrauli', 28.5244, 77.1855,
             'UNESCO World Heritage site, tallest brick minaret in world', 4.8, 450,
             250, 100, 100, 'Sunrise-Sunset', 'Oct-Apr'),
            
            # Mumbai
            ('Gateway of India', 'Mumbai', 'Monument', 'Colaba', 18.9431, 72.8244,
             'Iconic monument and starting point for island tours', 4.7, 480, 0, 0, 0, 'Always Open', 'Oct-May'),
            ('Marine Drive', 'Mumbai', 'Beach', 'Marine Drive', 19.0440, 72.8245,
             'Scenic coastal promenade with Arabian Sea views', 4.5, 380, 0, 0, 0, 'Always Open', 'Oct-May'),
            ('Siddhivinayak Temple', 'Mumbai', 'Religious', 'Prabhadevi', 19.0176, 72.8263,
             'Famous Hindu temple dedicated to Lord Ganesha', 4.8, 420, 0, 0, 0, '6AM-10PM', 'Year-round'),
            
            # Jaipur
            ('Hawa Mahal', 'Jaipur', 'Monument', 'Sanganeri Gate', 26.9250, 75.8217,
             'Iconic pink sandstone structure with 953 small windows', 4.6, 520,
             50, 25, 25, '9AM-5PM', 'Oct-Mar'),
            ('City Palace', 'Jaipur', 'Palace', 'Jaipur', 26.9254, 75.8245,
             'Royal palace with Indo-Aryan architecture', 4.7, 380, 150, 75, 75, '9:30AM-5PM', 'Oct-Apr'),
            ('Jantar Mantar', 'Jaipur', 'Monument', 'City Center', 26.9245, 75.8242,
             'UNESCO World Heritage astronomical observation site', 4.5, 300,
             100, 50, 50, '9AM-4:30PM', 'Oct-Mar'),
            
            # Goa
            ('Fort Aguada', 'Goa', 'Fort', 'Candolim', 15.4886, 73.7634,
             'Portuguese fortress with beach views and historic significance', 4.6, 340,
             0, 0, 0, '9AM-Sunset', 'Oct-May'),
            ('Bom Jesus Church', 'Goa', 'Church', 'Old Goa', 15.4972, 73.8999,
             'UNESCO World Heritage baroque church with famous crypt', 4.8, 420,
             0, 0, 0, '10AM-5PM', 'Year-round'),
            ('Dudhsagar Falls', 'Goa', 'Waterfall', 'North Goa', 15.3169, 73.9589,
             'Majestic waterfall on Goa-Karnataka border', 4.7, 480, 50, 30, 30, '9AM-5PM', 'Jun-Aug'),
            
            # Agra
            ('Taj Mahal', 'Agra', 'Monument', 'Taj Ganj', 27.1751, 78.0254,
             'UNESCO World Heritage white marble mausoleum', 4.9, 680,
             250, 125, 125, '6AM-7PM', 'Sep-Mar'),
            ('Agra Fort', 'Agra', 'Fort', 'Fatehabad Road', 27.1782, 78.0082,
             'UNESCO World Heritage Mughal fort with red sandstone walls', 4.7, 420,
             300, 150, 150, '6AM-6PM', 'Sep-Mar'),
            ('Fatehpur Sikri', 'Agra', 'Monument', 'Agra', 27.0898, 77.8762,
             'UNESCO World Heritage abandoned Mughal city', 4.6, 380,
             200, 100, 100, '6AM-6PM', 'Sep-Mar'),
            
            # Bangalore
            ('Vidhana Soudha', 'Bangalore', 'Monument', 'Cubbon Park', 13.0011, 77.5947,
             'Majestic Neo-Dravidian structure, seat of government', 4.5, 300,
             0, 0, 0, 'Guided tours only', 'Oct-Mar'),
            ('Lumbini Garden', 'Bangalore', 'Garden', 'Koramangala', 13.0347, 77.6265,
             'Botanical garden with themed sections and water features', 4.6, 280,
             30, 15, 15, '6AM-6PM', 'Year-round'),
            ('Tipu Sultan\'s Palace', 'Bangalore', 'Palace', 'Chikpet', 12.9716, 77.5987,
             'Historic palace with Indo-Islamic architecture', 4.4, 220,
             30, 15, 15, '10AM-5PM', 'Oct-May'),
            
            # Kolkata
            ('Victoria Memorial', 'Kolkata', 'Monument', 'Maidan', 22.5448, 88.3698,
             'White marble monument dedicated to Queen Victoria', 4.7, 450,
             150, 75, 75, '10AM-6PM', 'Oct-Mar'),
            ('Howrah Bridge', 'Kolkata', 'Bridge', 'Howrah', 22.5948, 88.3632,
             'Historic iron cantilever bridge over Hooghly River', 4.6, 380,
             0, 0, 0, 'Always Open', 'Oct-Mar'),
            ('Dakshineswar Temple', 'Kolkata', 'Temple', 'Dakshineswar', 22.6550, 88.3750,
             'Ancient Hindu temple with ornate architecture', 4.8, 420,
             0, 0, 0, '6AM-9PM', 'Year-round'),
            
            # Hyderabad
            ('Charminar', 'Hyderabad', 'Monument', 'Old City', 17.3607, 78.4740,
             'Iconic monument with four minarets and bazaar below', 4.7, 480,
             50, 25, 25, '9:30AM-5:30PM', 'Oct-Mar'),
            ('Golkonda Fort', 'Hyderabad', 'Fort', 'Hyderabad', 17.3850, 78.4089,
             'Historic fortress with palatial structures and light show', 4.8, 420,
             150, 75, 75, '9AM-5:30PM', 'Oct-May'),
            ('Hussain Sagar Lake', 'Hyderabad', 'Lake', 'Central Hyderabad', 17.3719, 78.4867,
             'Scenic artificial lake with Buddha statue and boating', 4.5, 350,
             0, 0, 0, 'Always Open', 'Oct-May'),
        ]
        
        for attraction in attractions_data:
            cursor = self.execute_query('''
                INSERT INTO attractions (name, city, category, address, latitude, longitude,
                                        description, rating, reviews_count, entry_fee_adult,
                                        entry_fee_child, entry_fee_senior, opening_time, best_time_to_visit)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', attraction)
        
        # Add some deals
        deals = [
            ('Hotel Monsoon Special', 'Hotels - 30% off', 'hotel', 1, 30,
             datetime.now().strftime('%Y-%m-%d'), (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d')),
            ('Restaurant Happy Hours', 'Restaurants - 25% off', 'restaurant', 1, 25,
             datetime.now().strftime('%Y-%m-%d'), (datetime.now() + timedelta(days=15)).strftime('%Y-%m-%d')),
            ('Attraction Combo Pass', 'Attractions - 40% off', 'attraction', 1, 40,
             datetime.now().strftime('%Y-%m-%d'), (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')),
        ]
        
        for deal in deals:
            cursor = self.execute_query('''
                INSERT INTO deals (title, description, entity_type, entity_id, discount_percentage,
                                  valid_from, valid_till)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', deal)
    
    # User Methods
    def register_user(self, name, email, password):
        """Register a new user"""
        try:
            hashed_password = self.hash_password(password)
            cursor = self.execute_query('''
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
            ''', (name, email, hashed_password))
            return {'success': True, 'user_id': cursor.lastrowid}
        except sqlite3.IntegrityError:
            return {'success': False, 'error': 'Email already registered'}
    
    def login_user(self, email, password):
        """Authenticate user login"""
        hashed_password = self.hash_password(password)
        user = self.fetch_one('''
            SELECT id, name, email FROM users WHERE email = ? AND password = ?
        ''', (email, hashed_password))
        return user
    
    def get_user(self, user_id):
        """Get user details"""
        return self.fetch_one('SELECT * FROM users WHERE id = ?', (user_id,))
    
    def update_user_profile(self, user_id, **kwargs):
        """Update user profile"""
        updates = ', '.join([f'{k} = ?' for k in kwargs.keys()])
        values = list(kwargs.values()) + [user_id]
        self.execute_query(f'UPDATE users SET {updates} WHERE id = ?', values)
        return self.get_user(user_id)
    
    # Hotel Methods
    def search_hotels(self, city=None, min_price=None, max_price=None, rating=None):
        """Search hotels with filters"""
        query = 'SELECT * FROM hotels WHERE 1=1'
        params = []
        
        if city:
            query += ' AND city = ?'
            params.append(city)
        if min_price:
            query += ' AND price_min >= ?'
            params.append(min_price)
        if max_price:
            query += ' AND price_max <= ?'
            params.append(max_price)
        if rating:
            query += ' AND rating >= ?'
            params.append(rating)
        
        return self.fetch_all(query, params) if params else self.fetch_all(query)
    
    def get_hotel_details(self, hotel_id):
        """Get complete hotel details"""
        hotel = self.fetch_one('SELECT * FROM hotels WHERE id = ?', (hotel_id,))
        if hotel:
            rooms = self.fetch_all('SELECT * FROM hotel_rooms WHERE hotel_id = ?', (hotel_id,))
            hotel['rooms'] = rooms
        return hotel
    
    def book_hotel(self, user_id, hotel_id, check_in, check_out, num_guests, total_price):
        """Create hotel booking"""
        booking_id = str(uuid.uuid4())
        cursor = self.execute_query('''
            INSERT INTO hotel_bookings (booking_id, user_id, hotel_id, check_in_date,
                                       check_out_date, num_guests, total_price)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (booking_id, user_id, hotel_id, check_in, check_out, num_guests, total_price))
        return {'success': True, 'booking_id': booking_id}
    
    # Restaurant Methods
    def search_restaurants(self, city=None, cuisine=None, min_rating=None):
        """Search restaurants with filters"""
        query = 'SELECT * FROM restaurants WHERE 1=1'
        params = []
        
        if city:
            query += ' AND city = ?'
            params.append(city)
        if cuisine:
            query += ' AND cuisine_type = ?'
            params.append(cuisine)
        if min_rating:
            query += ' AND rating >= ?'
            params.append(min_rating)
        
        return self.fetch_all(query, params) if params else self.fetch_all(query)
    
    def book_restaurant(self, user_id, restaurant_id, booking_date, booking_time, num_guests, total_price):
        """Create restaurant reservation"""
        booking_id = str(uuid.uuid4())
        cursor = self.execute_query('''
            INSERT INTO restaurant_bookings (booking_id, user_id, restaurant_id, booking_date,
                                            booking_time, num_guests, total_price)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (booking_id, user_id, restaurant_id, booking_date, booking_time, num_guests, total_price))
        return {'success': True, 'booking_id': booking_id}
    
    # Attraction Methods
    def search_attractions(self, city=None, category=None):
        """Search attractions with filters"""
        query = 'SELECT * FROM attractions WHERE 1=1'
        params = []
        
        if city:
            query += ' AND city = ?'
            params.append(city)
        if category:
            query += ' AND category = ?'
            params.append(category)
        
        return self.fetch_all(query, params) if params else self.fetch_all(query)
    
    def book_attraction(self, user_id, attraction_id, visit_date, num_adults, num_children, total_price):
        """Book attraction tickets"""
        booking_id = str(uuid.uuid4())
        qr_code = f"ATT-{booking_id[:8]}"
        cursor = self.execute_query('''
            INSERT INTO attraction_bookings (booking_id, user_id, attraction_id, visit_date,
                                            num_adults, num_children, total_price, qr_code)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (booking_id, user_id, attraction_id, visit_date, num_adults, num_children, total_price, qr_code))
        return {'success': True, 'booking_id': booking_id, 'qr_code': qr_code}
    
    # Deals and Offers
    def get_todays_deals(self):
        """Get current active deals"""
        today = datetime.now().strftime('%Y-%m-%d')
        return self.fetch_all('''
            SELECT * FROM deals WHERE valid_from <= ? AND valid_till >= ?
        ''', (today, today))
    
    # Analytics
    def get_cities(self):
        """Get all cities with attractions"""
        cities = self.fetch_all('SELECT DISTINCT city FROM hotels ORDER BY city')
        return [city['city'] for city in cities]
    
    def get_trending_destinations(self):
        """Get trending destinations based on bookings"""
        return self.fetch_all('''
            SELECT city, COUNT(*) as booking_count FROM hotel_bookings
            GROUP BY city ORDER BY booking_count DESC LIMIT 10
        ''')
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()

