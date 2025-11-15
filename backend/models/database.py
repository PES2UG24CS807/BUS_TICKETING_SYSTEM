from backend.config.config import DatabaseConfig

class Database:
    def __init__(self):
        self.config = DatabaseConfig()
        self.connection = self.config.get_connection()
    
    def execute_query(self, query, params=None):
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if query.strip().upper().startswith('SELECT'):
                result = cursor.fetchall()
            else:
                self.connection.commit()
                result = cursor.lastrowid
            
            cursor.close()
            return result
        except Exception as e:
            print(f"Database error: {e}")
            return None
    
    def close_connection(self):
        if self.connection:
            self.connection.close()