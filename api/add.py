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

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            # Set CORS headers
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            # Read request body
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            book_data = json.loads(post_data.decode())
            
            # Validate required fields
            required_fields = ['genre', 'title', 'author', 'year', 'publisher']
            for field in required_fields:
                if field not in book_data:
                    raise ValueError(f'Missing required field: {field}')
            
            # Connect to database
            conn = get_db_connection()
            
            # Insert new book
            with conn.cursor() as cursor:
                cursor.execute(
                    'INSERT INTO book (genre, title, author, year, publisher) VALUES (%s, %s, %s, %s, %s) RETURNING id',
                    (book_data['genre'], book_data['title'], book_data['author'], 
                     int(book_data['year']), book_data['publisher'])
                )
                result = cursor.fetchone()
                book_id = result['id']
                conn.commit()
            
            conn.close()
            
            # Return success response
            response = {'success': True, 'id': book_id, 'message': 'Book added successfully'}
            self.wfile.write(json.dumps(response).encode())
            
        except ValueError as ve:
            error_response = {'success': False, 'error': str(ve)}
            self.wfile.write(json.dumps(error_response).encode())
        except Exception as e:
            error_response = {'success': False, 'error': str(e), 'message': 'Failed to add book'}
            self.wfile.write(json.dumps(error_response).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()