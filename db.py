"""
Database management for SmartTrip application
Handles user authentication and storage
"""

import sqlite3
import hashlib
from datetime import datetime


class SmartTripDatabase:
    def __init__(self, db_name='smarttrip.db'):
        self.db_name = db_name
        self.connection = None
        self.cursor = None

    def connect(self):
        """Connect to the database"""
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
            print(f"[OK] Connected to database: {self.db_name}")
        except Exception as e:
            print(f"[ERROR] Database connection failed: {e}")

    def create_tables(self):
        """Create database tables"""
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    registered_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP
                )
            ''')
            self.connection.commit()
            print("[OK] Users table created successfully")
        except Exception as e:
            print(f"[ERROR] Table creation failed: {e}")

    def hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, full_name, email, password):
        """Register a new user"""
        try:
            hashed_password = self.hash_password(password)
            self.cursor.execute(
                'INSERT INTO users (full_name, email, password) VALUES (?, ?, ?)',
                (full_name, email, hashed_password)
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            print(f"[ERROR] Email already registered: {email}")
            return False
        except Exception as e:
            print(f"[ERROR] Registration failed: {e}")
            return False

    def login_user(self, email, password):
        """Authenticate user and update last login"""
        try:
            hashed_password = self.hash_password(password)
            self.cursor.execute(
                'SELECT * FROM users WHERE email = ? AND password = ?',
                (email, hashed_password)
            )
            user = self.cursor.fetchone()
            
            if user:
                # Update last login
                self.cursor.execute(
                    'UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?',
                    (user['id'],)
                )
                self.connection.commit()
                return dict(user)
            return None
        except Exception as e:
            print(f"[ERROR] Login failed: {e}")
            return None

    def get_user_by_email(self, email):
        """Get user by email"""
        try:
            self.cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
            user = self.cursor.fetchone()
            return dict(user) if user else None
        except Exception as e:
            print(f"[ERROR] Query failed: {e}")
            return None

    def get_all_users(self):
        """Get all users"""
        try:
            self.cursor.execute('SELECT * FROM users')
            users = self.cursor.fetchall()
            return [dict(user) for user in users]
        except Exception as e:
            print(f"[ERROR] Query failed: {e}")
            return []

    def delete_user(self, user_id):
        """Delete user by ID"""
        try:
            self.cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            self.connection.commit()
            return True
        except Exception as e:
            print(f"[ERROR] Delete failed: {e}")
            return False

    def clear_all_users(self):
        """Clear all users from database"""
        try:
            self.cursor.execute('DELETE FROM users')
            self.connection.commit()
            return True
        except Exception as e:
            print(f"[ERROR] Clear failed: {e}")
            return False

    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
