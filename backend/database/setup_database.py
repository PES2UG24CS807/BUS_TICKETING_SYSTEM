import mysql.connector
from mysql.connector import Error

def setup_database():
    try:
        # Connect to MySQL
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Basu@1234'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database if not exists
            cursor.execute("CREATE DATABASE IF NOT EXISTS Bus_Ticketing_System")
            cursor.execute("USE Bus_Ticketing_System")
            
            # Create tables
            tables = [
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    contact VARCHAR(10) NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS buses (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    bus_name VARCHAR(100) NOT NULL,
                    bus_type VARCHAR(50) NOT NULL,
                    source VARCHAR(100) NOT NULL,
                    destination VARCHAR(100) NOT NULL,
                    departure_time TIME NOT NULL,
                    arrival_time TIME NOT NULL,
                    fare DECIMAL(10,2) NOT NULL,
                    total_seats INT NOT NULL,
                    available_seats INT NOT NULL
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS bookings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    bus_id INT,
                    passenger_name VARCHAR(100) NOT NULL,
                    passenger_age INT,
                    passenger_gender ENUM('Male', 'Female', 'Other'),
                    seat_number VARCHAR(10),
                    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    total_amount DECIMAL(10,2) NOT NULL,
                    status ENUM('Confirmed', 'Pending', 'Cancelled') DEFAULT 'Confirmed'
                )
                """
            ]
            
            for table in tables:
                cursor.execute(table)
            
            # Insert sample data
            insert_sample_data(cursor)
            
            connection.commit()
            cursor.close()
            connection.close()
            
            print("✅ Database setup completed successfully!")
            
    except Error as e:
        print(f"❌ Database setup failed: {e}")

def insert_sample_data(cursor):
    # Insert sample user
    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                INSERT INTO users (username, email, contact, password) 
                VALUES ('John Doe', 'john@example.com', '9876543210', '5f4dcc3b5aa765d61d8327deb882cf99')
            """)
    except:
        pass
    
    # Insert sample buses
    try:
        cursor.execute("SELECT COUNT(*) FROM buses")
        if cursor.fetchone()[0] == 0:
            sample_buses = [
                ("Volvo AC Sleeper", "AC Sleeper", "Bangalore", "Mumbai", "20:00:00", "08:00:00", 1250.00, 40, 35),
                ("Mercedes Multi-Axle", "AC Semi-Sleeper", "Bangalore", "Mumbai", "21:00:00", "09:00:00", 1100.00, 42, 38),
            ]
            
            for bus in sample_buses:
                cursor.execute("""
                    INSERT INTO buses (bus_name, bus_type, source, destination, departure_time, arrival_time, fare, total_seats, available_seats)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, bus)
    except:
        pass

if __name__ == "__main__":
    setup_database()