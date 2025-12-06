import sqlite3
from werkzeug.security import generate_password_hash

def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    
    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT DEFAULT 'Active'
        )
    ''')
    
    # Create default admin user if not exists
    c.execute("SELECT COUNT(*) FROM users WHERE username = 'admin'")
    if c.fetchone()[0] == 0:
        hashed_password = generate_password_hash('admin123')
        c.execute("INSERT INTO users (username, password, role, status) VALUES (?, ?, ?, ?)",
                  ('admin', hashed_password, 'admin', 'Active'))
    
    # Create some sample users
    sample_users = [
        ('user1', generate_password_hash('pass123'), 'user', 'Active'),
        ('user2', generate_password_hash('pass123'), 'user', 'Inactive'),
        ('john_doe', generate_password_hash('password123'), 'user', 'Active')
    ]
    
    for user in sample_users:
        try:
            c.execute("INSERT OR IGNORE INTO users (username, password, role, status) VALUES (?, ?, ?, ?)", user)
        except:
            pass
    
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn