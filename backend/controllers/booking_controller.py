from backend.models.database import Database
from datetime import datetime

class BookingController:
    def __init__(self):
        self.db = Database()
    
    def create_booking(self, user_id, schedule_id, passenger_name, passenger_age, passenger_gender, seat_count):
        try:
            # Call the stored procedure
            query = "CALL BookTicket(%s, %s, %s)"
            result = self.db.execute_query(query, (user_id, schedule_id, seat_count))
            
            if result:
                booking_id = result[0][0] if isinstance(result[0], tuple) else result[0]
                return True, booking_id
            else:
                return False, "Booking failed"
                
        except Exception as e:
            return False, f"Booking failed: {str(e)}"
    
    def get_user_bookings(self, user_id):
        try:
            query = """
            SELECT 
                b.booking_id,
                bus.bus_name,
                CONCAT(r.source, ' → ', r.destination) as route,
                s.departure_time,
                b.total_amount,
                b.status
            FROM Booking b
            JOIN Schedule s ON b.schedule_id = s.schedule_id
            JOIN Bus bus ON s.bus_id = bus.bus_id
            JOIN Route r ON s.route_id = r.route_id
            WHERE b.user_id = %s
            ORDER BY b.booking_date DESC
            """
            bookings = self.db.execute_query(query, (user_id,))
            return True, bookings
        except Exception as e:
            return False, f"Failed to get bookings: {str(e)}"
    
    def cancel_booking(self, booking_id):
        try:
            query = "CALL CancelBooking(%s)"
            self.db.execute_query(query, (booking_id,))
            return True, "Booking cancelled successfully"
        except Exception as e:
            return False, f"Failed to cancel booking: {str(e)}"