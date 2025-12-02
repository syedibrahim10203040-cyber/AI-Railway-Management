import sqlite3
import os

DB_NAME = "railway_management.db"

def get_connection():
    """Create and return database connection"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """Create all necessary tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK (role IN ('admin', 'staff', 'passenger')),
            full_name TEXT,
            email TEXT,
            phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create trains table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS trains (
            train_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            departure_time TEXT NOT NULL,
            arrival_time TEXT NOT NULL,
            seats INTEGER NOT NULL,
            price REAL NOT NULL
        )
    ''')
    
    # Create passengers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS passengers (
            passenger_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            phone TEXT NOT NULL,
            cnic TEXT NOT NULL UNIQUE
        )
    ''')
    
    # Create bookings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            passenger_id INTEGER NOT NULL,
            train_id INTEGER NOT NULL,
            booking_date TEXT NOT NULL,
            journey_date TEXT NOT NULL,
            seats_booked INTEGER NOT NULL,
            total_fare REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'confirmed',
            FOREIGN KEY (passenger_id) REFERENCES passengers (passenger_id),
            FOREIGN KEY (train_id) REFERENCES trains (train_id)
        )
    ''')
    
    # Create default admin user if not exists
    cursor.execute('''
        INSERT OR IGNORE INTO users (username, password, role, full_name, email)
        VALUES ('admin', 'admin123', 'admin', 'System Administrator', 'admin@railway.com')
    ''')
    
    conn.commit()
    conn.close()

def execute_query(query, params=()):
    """Execute a query that doesn't return data (INSERT, UPDATE, DELETE)"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()
    return cursor.lastrowid

def fetch_all(query, params=()):
    """Execute a query and return all results"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def fetch_one(query, params=()):
    """Execute a query and return one result"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchone()
    conn.close()
    return result

# Initialize database on import
if not os.path.exists(DB_NAME):
    create_tables()
