from http.server import BaseHTTPRequestHandler
import json
import psycopg2
from psycopg2.extras import RealDictCursor
import os

def get_db_connection():
    """Create a database connection using Vercel Postgres"""
    return psycopg2.connect(
        os.environ.get('POSTGRES_URL'),
        cursor_factory=RealDictCursor
    )

def init_database(conn):
    """Initialize the database table if it doesn't exist"""
    with conn.cursor() as cursor:
        # Create table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS book (
                id SERIAL PRIMARY KEY,
                genre TEXT NOT NULL,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER NOT NULL,
                publisher TEXT NOT NULL
            )
        ''')
        
        # Check if table is empty
        cursor.execute('SELECT COUNT(*) as count FROM book')
        count = cursor.fetchone()['count']
        
        if count == 0:
            # Insert sample data
            sample_books = [
                ('Fiction', 'To Kill a Mockingbird', 'Harper Lee', 2007, 'J.B. Lippincott & Co.'),
                ('Fiction', 'Sapiens: A Brief History of Humankind', 'Yuval Noah Harari', 2014, 'Harper'),
                ('Fiction', '1984', 'George Orwell', 2000, 'Secker & Warburg')
            ]
            cursor.executemany(
                'INSERT INTO book (genre, title, author, year, publisher) VALUES (%s, %s, %s, %s, %s)',
                sample_books
            )
        
        conn.commit()

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Set CORS headers
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            # Connect to database
            conn = get_db_connection()
            
            # Initialize database
            init_database(conn)
            
            # Fetch all books
            with conn.cursor() as cursor:
                cursor.execute('SELECT * FROM book ORDER BY id')
                books = cursor.fetchall()
            
            conn.close()
            
            # Return books as JSON
            self.wfile.write(json.dumps(books).encode())
            
        except Exception as e:
            error_response = {'error': str(e), 'message': 'Failed to fetch books'}
            self.wfile.write(json.dumps(error_response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()