from backend.models.database import Database
import hashlib

class AuthController:
    def __init__(self):
        self.db = Database()
    
    def hash_password(self, password):
        return hashlib.md5(password.encode()).hexdigest()
    
    def register_user(self, username, email, contact, password):
        try:
            # Check if user exists
            check_query = "SELECT * FROM users WHERE email = %s"
            existing_user = self.db.execute_query(check_query, (email,))
            
            if existing_user:
                return False, "Email already exists"
            
            # Insert new user
            hashed_password = self.hash_password(password)
            insert_query = """
            INSERT INTO users (username, email, contact, password) 
            VALUES (%s, %s, %s, %s)
            """
            user_id = self.db.execute_query(insert_query, (username, email, contact, hashed_password))
            
            return True, f"User registered successfully with ID: {user_id}"
            
        except Exception as e:
            return False, f"Registration failed: {str(e)}"
    
    def login_user(self, email, password):
        try:
            hashed_password = self.hash_password(password)
            query = "SELECT id, username, email FROM users WHERE email = %s AND password = %s"
            user = self.db.execute_query(query, (email, hashed_password))
            
            if user:
                return True, {
                    'id': user[0][0],
                    'username': user[0][1],
                    'email': user[0][2]
                }
            else:
                return False, "Invalid email or password"
                
        except Exception as e:
            return False, f"Login failed: {str(e)}"