import sqlite3
import random

class Database:
    def __init__(self, db_name='safenight.db'):
        self.db_name = db_name
        self._initialize_db()

    def _get_connection(self):
        """Creates and returns a database connection."""
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row # Allows accessing columns by name
        return conn

    def _initialize_db(self):
        """Initializes the database tables."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # 1. Users Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT,
                password TEXT NOT NULL,
                user_type TEXT NOT NULL
            )
        ''')
        
        # 2. Agents Table (Stores agent-specific profile data, linked to users.id)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agents (
                user_id INTEGER PRIMARY KEY,
                experience INTEGER NOT NULL,
                bio TEXT,
                rating REAL DEFAULT 0.0,
                is_available BOOLEAN DEFAULT 1,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')

        # 3. Bookings Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                client_id INTEGER NOT NULL,
                agent_id INTEGER NOT NULL,
                start_location TEXT NOT NULL,
                end_location TEXT NOT NULL,
                distance REAL NOT NULL,
                price REAL NOT NULL,
                status TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (client_id) REFERENCES users(id),
                FOREIGN KEY (agent_id) REFERENCES users(id)
            )
        ''')
        
        conn.commit()
        conn.close()

    # --- User/Authentication Methods ---
    
    def get_user_by_email(self, email):
        """Retrieves a user by email."""
        conn = self._get_connection()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()
        # Convert sqlite3.Row object to a standard dict for consistency
        return dict(user) if user else None

    def create_user(self, user_data):
        """Creates a new user and returns their ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO users (name, email, phone, password, user_type)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            user_data['name'], 
            user_data['email'], 
            user_data['phone'], 
            user_data['password'], 
            user_data['user_type']
        ))
        
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return user_id

    # --- Agent Methods ---
    
    def create_agent(self, agent_data):
        """Creates an agent profile associated with a user ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO agents (user_id, experience, bio, rating, is_available)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            agent_data['user_id'], 
            agent_data['experience'], 
            agent_data['bio'], 
            agent_data['rating'], 
            agent_data['is_available']
        ))
        
        conn.commit()
        conn.close()

    def get_available_agents(self):
        """Fetches available agents by joining user and agent tables."""
        conn = self._get_connection()
        agents = conn.execute('''
            SELECT 
                u.id, 
                u.name, 
                u.email, 
                u.phone, 
                a.experience, 
                a.bio, 
                a.rating
            FROM users u
            JOIN agents a ON u.id = a.user_id
            WHERE u.user_type = 'agent' AND a.is_available = 1
        ''').fetchall()
        conn.close()
        
        # Convert to list of dictionaries
        return [dict(agent) for agent in agents]

    def get_agent_by_id(self, agent_id):
        """Retrieves a single agent by their user ID."""
        conn = self._get_connection()
        agent = conn.execute('''
            SELECT 
                u.id, 
                u.name, 
                u.email, 
                u.phone, 
                a.experience, 
                a.bio, 
                a.rating
            FROM users u
            JOIN agents a ON u.id = a.user_id
            WHERE u.id = ? AND u.user_type = 'agent'
        ''', (agent_id,)).fetchone()
        conn.close()
        
        return dict(agent) if agent else None
        
    # --- Booking Methods ---

    def create_booking(self, booking_data):
        """Creates a new booking and returns its ID."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO bookings (client_id, agent_id, start_location, end_location, distance, price, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            booking_data['client_id'], 
            booking_data['agent_id'], 
            booking_data['start_location'], 
            booking_data['end_location'], 
            booking_data['distance'], 
            booking_data['price'], 
            booking_data['status']
        ))
        
        booking_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return booking_id