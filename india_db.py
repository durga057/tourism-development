import sqlite3
import json
from datetime import datetime, timedelta
import hashlib
import secrets
import os

class IndiaDatabase:
    def __init__(self, db_name='india_travel.db'):
        self.db_name = db_name
        self.conn = None
        self.init_db()
    
    def init_db(self):
        """Initialize database with all tables"""
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row
        cursor = self.conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                name TEXT NOT NULL,
                phone TEXT,
                country TEXT DEFAULT 'India',
                state TEXT,
                city TEXT,
                preferences TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')
        
        # Hotels table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hotels (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                state TEXT NOT NULL,
                address TEXT,
                latitude REAL,
                longitude REAL,
                phone TEXT,
                email TEXT,
                website TEXT,
                rating REAL,
                reviews_count INTEGER,
                price_per_night REAL,
                image_url TEXT,
                description TEXT,
                amenities TEXT,
                rooms_available INTEGER,
                checkin_time TEXT,
                checkout_time TEXT,
                cancellation_policy TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Restaurants table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS restaurants (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                state TEXT NOT NULL,
                address TEXT,
                latitude REAL,
                longitude REAL,
                phone TEXT,
                cuisine_type TEXT,
                rating REAL,
                reviews_count INTEGER,
                average_cost REAL,
                image_url TEXT,
                description TEXT,
                opening_hours TEXT,
                features TEXT,
                veg_options BOOLEAN,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Attractions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attractions (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                state TEXT NOT NULL,
                category TEXT,
                description TEXT,
                latitude REAL,
                longitude REAL,
                address TEXT,
                phone TEXT,
                entry_fee REAL,
                opening_hours TEXT,
                rating REAL,
                reviews_count INTEGER,
                image_url TEXT,
                best_time_to_visit TEXT,
                duration_hours REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Hotel Bookings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hotel_bookings (
                id INTEGER PRIMARY KEY,
                booking_id TEXT UNIQUE NOT NULL,
                user_id INTEGER NOT NULL,
                hotel_id INTEGER NOT NULL,
                checkin_date DATE NOT NULL,
                checkout_date DATE NOT NULL,
                rooms_count INTEGER,
                guests_count INTEGER,
                total_price REAL,
                status TEXT DEFAULT 'confirmed',
                payment_status TEXT DEFAULT 'pending',
                payment_method TEXT,
                special_requests TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (hotel_id) REFERENCES hotels(id)
            )
        ''')
        
        # Restaurant Reservations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS restaurant_reservations (
                id INTEGER PRIMARY KEY,
                reservation_id TEXT UNIQUE NOT NULL,
                user_id INTEGER NOT NULL,
                restaurant_id INTEGER NOT NULL,
                reservation_date DATE NOT NULL,
                reservation_time TIME NOT NULL,
                guests_count INTEGER,
                table_type TEXT,
                total_price REAL,
                status TEXT DEFAULT 'confirmed',
                special_requests TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
            )
        ''')
        
        # Attraction Tickets table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attraction_tickets (
                id INTEGER PRIMARY KEY,
                ticket_id TEXT UNIQUE NOT NULL,
                user_id INTEGER NOT NULL,
                attraction_id INTEGER NOT NULL,
                visit_date DATE NOT NULL,
                ticket_count INTEGER,
                ticket_type TEXT,
                total_price REAL,
                status TEXT DEFAULT 'confirmed',
                qr_code TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (attraction_id) REFERENCES attractions(id)
            )
        ''')
        
        # Itineraries table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS itineraries (
                id INTEGER PRIMARY KEY,
                itinerary_id TEXT UNIQUE NOT NULL,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                start_date DATE NOT NULL,
                end_date DATE NOT NULL,
                budget REAL,
                spent REAL DEFAULT 0,
                destinations TEXT,
                activities TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        # Reviews table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                entity_type TEXT NOT NULL,
                entity_id INTEGER NOT NULL,
                rating REAL NOT NULL,
                comment TEXT,
                images TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        self.conn.commit()
        self.populate_indian_data()
    
    def populate_indian_data(self):
        """Populate database with real Indian travel data"""
        cursor = self.conn.cursor()
        
        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM hotels")
        if cursor.fetchone()[0] > 0:
            return
        
        # Indian Hotels Data
        hotels_data = [
            # Delhi Hotels
            ('Taj Mahal Hotel', 'Delhi', 'Delhi', 'Mansingh Road, New Delhi', 28.6008, 77.1985, '+91-11-66103000', 'taj@tajhotels.com', 'www.tajhotels.com', 4.8, 2450, 12000, 'images/taj-delhi.jpg', 'Iconic luxury hotel in heart of Delhi', json.dumps(['WiFi', 'AC', 'Restaurant', 'Gym', 'Spa', 'Conference']), 45, '14:00', '12:00', 'Free cancellation up to 48 hours'),
            ('The Leela Palace Delhi', 'Delhi', 'Delhi', 'Chanakyapuri, New Delhi', 28.5705, 77.2075, '+91-11-40606600', 'reservations@leelapalace.com', 'www.theleela.com', 4.9, 3200, 18000, 'images/leela-delhi.jpg', 'Ultra-luxury 5-star palace hotel', json.dumps(['WiFi', 'Pool', 'Spa', 'Fine Dining', 'Gym', 'Business Center']), 60, '14:00', '12:00', 'Free cancellation up to 7 days'),
            ('Hotel Claridges Delhi', 'Delhi', 'Delhi', 'Sujan Singh Park, New Delhi', 28.5948, 77.2139, '+91-11-46641111', 'reservations@claridges.in', 'www.claridges.co.in', 4.7, 1850, 8000, 'images/claridges.jpg', 'Heritage luxury hotel with modern amenities', json.dumps(['WiFi', 'Restaurant', 'Bar', 'Gym', 'Conference']), 50, '14:00', '12:00', 'Free cancellation up to 72 hours'),
            
            # Mumbai Hotels
            ('The Taj Hotel Mumbai', 'Mumbai', 'Maharashtra', 'Apollo Bunder, Colaba', 18.9520, 72.8235, '+91-22-66653000', 'taj@tajhotels.com', 'www.tajhotels.com', 4.9, 3500, 15000, 'images/taj-mumbai.jpg', 'Iconic beachfront luxury hotel', json.dumps(['WiFi', 'Sea View', 'Pool', 'Fine Dining', 'Spa', 'Gym']), 100, '14:00', '12:00', 'Free cancellation up to 48 hours'),
            ('The Four Seasons Mumbai', 'Mumbai', 'Maharashtra', 'Worli, Mumbai', 19.0050, 72.8216, '+91-22-66657777', 'reservations@fourseasons.com', 'www.fourseasons.com', 4.8, 2100, 20000, 'images/fourseasons.jpg', 'Ultra-luxury hotel with panoramic views', json.dumps(['WiFi', 'Pool', 'Gym', 'Spa', 'Fine Dining']), 80, '14:00', '12:00', 'Free cancellation up to 7 days'),
            ('Oberoi Hotel Mumbai', 'Mumbai', 'Maharashtra', 'Nariman Point, Mumbai', 18.9596, 72.8276, '+91-22-66328282', 'reservations@oberoi.com', 'www.oberoi.com', 4.7, 1600, 10000, 'images/oberoi.jpg', 'Business-luxury hotel in business district', json.dumps(['WiFi', 'Restaurant', 'Gym', 'Business Center']), 70, '14:00', '12:00', 'Free cancellation up to 72 hours'),
            
            # Jaipur Hotels
            ('Rambagh Palace', 'Jaipur', 'Rajasthan', 'Bhawani Singh Marg, Jaipur', 26.9124, 75.8147, '+91-141-2213333', 'reservations@rambagh.com', 'www.rambagh.com', 4.8, 1900, 11000, 'images/rambagh.jpg', 'Royal heritage palace converted to luxury hotel', json.dumps(['WiFi', 'Pool', 'Heritage', 'Fine Dining', 'Spa']), 65, '14:00', '12:00', 'Free cancellation up to 72 hours'),
            ('Nahargarh Haveli', 'Jaipur', 'Rajasthan', 'Nahargarh Fort, Jaipur', 26.9250, 75.8200, '+91-141-2411266', 'info@nahargarhhaveli.com', 'www.nahargarhhaveli.com', 4.6, 980, 6000, 'images/nahargarh.jpg', 'Heritage haveli with fort views', json.dumps(['WiFi', 'Fort View', 'Restaurant', 'Heritage']), 35, '14:00', '12:00', 'Free cancellation up to 48 hours'),
            
            # Goa Hotels
            ('Taj Exotica Resort & Spa Goa', 'Goa', 'Goa', 'Benaulim, South Goa', 15.2722, 73.8970, '+91-832-6654545', 'taj@tajhotels.com', 'www.tajhotels.com', 4.8, 2200, 9000, 'images/taj-goa.jpg', 'Beachfront luxury resort with spa', json.dumps(['WiFi', 'Beach', 'Pool', 'Spa', 'Water Sports', 'Fine Dining']), 120, '14:00', '12:00', 'Free cancellation up to 48 hours'),
            ('Leela Goa', 'Goa', 'Goa', 'Mobor Beach, Cavelossim', 15.2658, 73.9294, '+91-832-3731444', 'reservations@leelagoa.com', 'www.theleela.com', 4.7, 1700, 12000, 'images/leela-goa.jpg', 'Beachfront resort with water sports', json.dumps(['WiFi', 'Beach', 'Water Sports', 'Spa', 'Restaurant']), 150, '14:00', '12:00', 'Free cancellation up to 7 days'),
        ]
        
        for hotel in hotels_data:
            cursor.execute('''
                INSERT INTO hotels (name, city, state, address, latitude, longitude, phone, email, website, rating, reviews_count, price_per_night, image_url, description, amenities, rooms_available, checkin_time, checkout_time, cancellation_policy)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', hotel)
        
        # Indian Restaurants Data
        restaurants_data = [
            # Delhi Restaurants
            ('Afsana Restaurant', 'Delhi', 'Delhi', 'Chandni Chowk, Old Delhi', 28.6411, 77.2299, '+91-11-23262009', 'North Indian', 4.6, 1200, 300, 'images/afsana.jpg', 'Famous for Nihari and Biryani', json.dumps(['Dine-in', 'Takeaway', 'Affordable']), True),
            ('Indian Accent', 'Delhi', 'Delhi', 'The Lodhi, New Delhi', 28.5920, 77.2189, '+91-11-41165060', 'Modern Indian', 4.8, 2100, 2000, 'images/indian-accent.jpg', 'Contemporary Indian fine dining', json.dumps(['Fine Dining', 'Reservations Required', 'Wine List']), True),
            ('Karim\'s', 'Delhi', 'Delhi', 'Jama Masjid, Old Delhi', 28.6562, 77.2265, '+91-11-23260909', 'Mughlai', 4.5, 1850, 250, 'images/karims.jpg', 'Historic Mughlai cuisine since 1913', json.dumps(['Budget-friendly', 'Historic', 'Takeaway']), False),
            
            # Mumbai Restaurants
            ('Mahesh Lunch Home', 'Mumbai', 'Maharashtra', 'Colaba, Mumbai', 18.9520, 72.8235, '+91-22-66633006', 'Seafood', 4.7, 1500, 1500, 'images/mahesh.jpg', 'Premium seafood restaurant', json.dumps(['Fine Dining', 'Reservations', 'Sea View']), True),
            ('Trishna', 'Mumbai', 'Maharashtra', 'Fort, Mumbai', 18.9649, 72.8345, '+91-22-66134200', 'Seafood', 4.6, 1300, 1200, 'images/trishna.jpg', 'Historic seafood since 1977', json.dumps(['Fine Dining', 'Reservations', 'Historic']), True),
            ('Badshah Snacks', 'Mumbai', 'Maharashtra', 'Mohammed Ali Road, Mumbai', 19.0066, 72.8191, '+91-22-69218424', 'Street Food', 4.5, 980, 50, 'images/badshah.jpg', 'Famous pav bhaji and falafel', json.dumps(['Street Food', 'Affordable', 'Takeaway']), True),
            
            # Jaipur Restaurants
            ('Niros', 'Jaipur', 'Rajasthan', 'MI Road, Jaipur', 26.9082, 75.7875, '+91-141-2375493', 'North Indian', 4.5, 1100, 400, 'images/niros.jpg', 'Famous for Rajasthani and North Indian', json.dumps(['Family-friendly', 'Affordable']), True),
            ('Peacock Restaurant', 'Jaipur', 'Rajasthan', 'Nahargarh Fort, Jaipur', 26.9250, 75.8200, '+91-141-2411266', 'Multi-cuisine', 4.6, 850, 600, 'images/peacock.jpg', 'Fine dining with fort views', json.dumps(['Fine Dining', 'Fort View', 'Reservations']), True),
        ]
        
        for restaurant in restaurants_data:
            cursor.execute('''
                INSERT INTO restaurants (name, city, state, address, latitude, longitude, phone, cuisine_type, rating, reviews_count, average_cost, image_url, description, features, veg_options)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', restaurant)
        
        # Indian Attractions Data
        attractions_data = [
            # Delhi Attractions
            ('Taj Mahal', 'Agra', 'Uttar Pradesh', 'Monument', 'UNESCO World Heritage Site - Symbol of love', 27.1751, 78.0421, 'Agra', '+91-562-2226431', 200, '06:00-18:00', 4.8, 5000, 'images/tajmahal.jpg', 'Nov-Feb', 2.5),
            ('Red Fort', 'Delhi', 'Delhi', 'Historic Site', 'Ancient fortress palace of Mughal emperors', 28.6561, 77.2410, 'Old Delhi', '+91-11-23276380', 250, '09:30-16:30', 4.5, 3500, 'images/redfort.jpg', 'Oct-Mar', 2.0),
            ('Qutub Minar', 'Delhi', 'Delhi', 'Monument', 'Historic minaret built in 1193', 28.5244, 77.1855, 'South Delhi', '+91-11-41618252', 75, '07:00-17:00', 4.6, 2100, 'images/qutub.jpg', 'Oct-Mar', 1.5),
            ('India Gate', 'Delhi', 'Delhi', 'Monument', 'War memorial and architectural landmark', 28.6129, 77.2295, 'New Delhi', '+91-11-69161700', 0, '24/7', 4.7, 4200, 'images/indiagate.jpg', 'Oct-Mar', 1.0),
            
            # Mumbai Attractions
            ('Gateway of India', 'Mumbai', 'Maharashtra', 'Monument', 'Iconic arched gateway on Arabian Sea', 18.9520, 72.8347, 'Mumbai', 'N/A', 0, '24/7', 4.6, 3100, 'images/gateway.jpg', 'All year', 1.0),
            ('Haji Ali Mosque', 'Mumbai', 'Maharashtra', 'Religious Site', 'Mosque on small island in Arabian Sea', 19.0222, 72.8303, 'Mumbai', '+91-22-69179500', 0, '05:30-22:00', 4.5, 1800, 'images/hajiAli.jpg', 'All year', 1.0),
            ('Chhatrapati Shivaji Terminus', 'Mumbai', 'Maharashtra', 'Historic Site', 'UNESCO heritage railway station', 18.9675, 72.8194, 'Mumbai', '+91-22-22614500', 50, '06:00-22:00', 4.5, 2200, 'images/cst.jpg', 'All year', 1.5),
            
            # Jaipur Attractions
            ('City Palace', 'Jaipur', 'Rajasthan', 'Palace', 'Royal palace still partially inhabited', 26.9247, 75.8245, 'Jaipur', '+91-141-2505316', 200, '09:30-16:30', 4.5, 1500, 'images/citypalace.jpg', 'Oct-Mar', 2.0),
            ('Hawa Mahal', 'Jaipur', 'Rajasthan', 'Monument', 'Pink sandstone structure with 953 tiny windows', 26.9245, 75.8257, 'Jaipur', '+91-141-2562475', 50, '09:00-17:30', 4.6, 2800, 'images/hawamahal.jpg', 'Oct-Mar', 1.0),
            ('Jantar Mantar', 'Jaipur', 'Rajasthan', 'Historic Site', 'UNESCO heritage stone astronomical instruments', 26.9245, 75.8257, 'Jaipur', '+91-141-2565076', 100, '09:00-17:30', 4.4, 950, 'images/jantarmantar.jpg', 'Oct-Mar', 1.5),
            
            # Goa Attractions
            ('Basilica of Bom Jesus', 'Goa', 'Goa', 'Religious Site', 'UNESCO heritage church with St. Francis Xavier\'s relics', 15.4909, 73.8530, 'Old Goa', '+91-832-2286621', 0, '10:00-17:30', 4.7, 1200, 'images/bomjesus.jpg', 'All year', 2.0),
            ('Fort Aguada', 'Goa', 'Goa', 'Historic Site', 'Portuguese fortress overlooking Aguada Bay', 15.4833, 73.8197, 'North Goa', '+91-832-2477000', 50, '09:00-17:30', 4.5, 1100, 'images/fortaguada.jpg', 'Oct-Apr', 1.5),
        ]
        
        for attraction in attractions_data:
            cursor.execute('''
                INSERT INTO attractions (name, city, state, category, description, latitude, longitude, address, phone, entry_fee, opening_hours, rating, reviews_count, image_url, best_time_to_visit, duration_hours)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', attraction)
        
        self.conn.commit()
    
    def hash_password(self, password):
        """Hash password with salt"""
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return f"{salt}${pwd_hash.hex()}"
    
    def verify_password(self, password, pwd_hash):
        """Verify password against hash"""
        try:
            salt, hash_val = pwd_hash.split('$')
            new_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
            return new_hash.hex() == hash_val
        except:
            return False
    
    def register_user(self, email, password, name, phone=None, state=None, city=None):
        """Register new user"""
        try:
            cursor = self.conn.cursor()
            pwd_hash = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users (email, password_hash, name, phone, state, city)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (email, pwd_hash, name, phone, state, city))
            self.conn.commit()
            return {'success': True, 'message': 'User registered successfully'}
        except sqlite3.IntegrityError:
            return {'success': False, 'message': 'Email already registered'}
    
    def login_user(self, email, password):
        """Authenticate user"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
        user = cursor.fetchone()
        
        if user and self.verify_password(password, user['password_hash']):
            cursor.execute('UPDATE users SET last_login = ? WHERE id = ?', 
                         (datetime.now().isoformat(), user['id']))
            self.conn.commit()
            return {
                'success': True,
                'user': {
                    'id': user['id'],
                    'email': user['email'],
                    'name': user['name'],
                    'phone': user['phone'],
                    'state': user['state'],
                    'city': user['city']
                }
            }
        return {'success': False, 'message': 'Invalid credentials'}
    
    def get_hotels_by_city(self, city):
        """Get all hotels in a city"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM hotels WHERE city = ? ORDER BY rating DESC', (city,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_attractions_by_city(self, city):
        """Get all attractions in a city"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM attractions WHERE city = ? ORDER BY rating DESC', (city,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_restaurants_by_city(self, city):
        """Get all restaurants in a city"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM restaurants WHERE city = ? ORDER BY rating DESC', (city,))
        return [dict(row) for row in cursor.fetchall()]
    
    def create_hotel_booking(self, user_id, hotel_id, checkin_date, checkout_date, rooms_count, guests_count, payment_method='credit_card'):
        """Create hotel booking"""
        try:
            cursor = self.conn.cursor()
            booking_id = f"HBK{secrets.token_hex(4).upper()}"
            
            # Calculate total price
            cursor.execute('SELECT price_per_night FROM hotels WHERE id = ?', (hotel_id,))
            hotel = cursor.fetchone()
            
            from datetime import datetime as dt
            checkin = dt.strptime(checkin_date, '%Y-%m-%d')
            checkout = dt.strptime(checkout_date, '%Y-%m-%d')
            nights = (checkout - checkin).days
            total_price = hotel['price_per_night'] * rooms_count * nights
            
            cursor.execute('''
                INSERT INTO hotel_bookings (booking_id, user_id, hotel_id, checkin_date, checkout_date, rooms_count, guests_count, total_price, payment_method)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (booking_id, user_id, hotel_id, checkin_date, checkout_date, rooms_count, guests_count, total_price, payment_method))
            self.conn.commit()
            
            return {
                'success': True,
                'booking_id': booking_id,
                'total_price': total_price,
                'message': 'Hotel booked successfully'
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def create_restaurant_reservation(self, user_id, restaurant_id, reservation_date, reservation_time, guests_count, table_type='standard'):
        """Create restaurant reservation"""
        try:
            cursor = self.conn.cursor()
            reservation_id = f"RES{secrets.token_hex(4).upper()}"
            
            # Calculate cost (assume 500 per person)
            total_price = guests_count * 500
            
            cursor.execute('''
                INSERT INTO restaurant_reservations (reservation_id, user_id, restaurant_id, reservation_date, reservation_time, guests_count, table_type, total_price)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (reservation_id, user_id, restaurant_id, reservation_date, reservation_time, guests_count, table_type, total_price))
            self.conn.commit()
            
            return {
                'success': True,
                'reservation_id': reservation_id,
                'total_price': total_price,
                'message': 'Reservation confirmed'
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def create_attraction_ticket(self, user_id, attraction_id, visit_date, ticket_count, ticket_type='standard'):
        """Create attraction ticket booking"""
        try:
            cursor = self.conn.cursor()
            ticket_id = f"TKT{secrets.token_hex(4).upper()}"
            
            cursor.execute('SELECT entry_fee FROM attractions WHERE id = ?', (attraction_id,))
            attraction = cursor.fetchone()
            total_price = attraction['entry_fee'] * ticket_count
            
            cursor.execute('''
                INSERT INTO attraction_tickets (ticket_id, user_id, attraction_id, visit_date, ticket_count, ticket_type, total_price)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (ticket_id, user_id, attraction_id, visit_date, ticket_count, ticket_type, total_price))
            self.conn.commit()
            
            return {
                'success': True,
                'ticket_id': ticket_id,
                'total_price': total_price,
                'qr_code': ticket_id,
                'message': 'Ticket booked successfully'
            }
        except Exception as e:
            return {'success': False, 'message': str(e)}

# Initialize database on module import
if not os.path.exists('india_travel.db'):
    db = IndiaDatabase()
else:
    db = IndiaDatabase('india_travel.db')
