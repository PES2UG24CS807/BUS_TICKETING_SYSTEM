from backend.models.database import Database

class BusController:
    def __init__(self):
        self.db = Database()
    
    def search_buses(self, source, destination, date):
        try:
            query = """
            SELECT 
                s.schedule_id,
                b.bus_name,
                b.bus_type,
                b.total_seats,
                r.source,
                r.destination,
                s.departure_time,
                s.arrival_time,
                s.fare,
                (b.total_seats - IFNULL(booked.seat_count, 0)) as available_seats
            FROM Schedule s
            JOIN Bus b ON s.bus_id = b.bus_id
            JOIN Route r ON s.route_id = r.route_id
            LEFT JOIN (
                SELECT bus_id, COUNT(*) as seat_count 
                FROM Tickets 
                WHERE journey_date = %s 
                GROUP BY bus_id
            ) booked ON b.bus_id = booked.bus_id
            WHERE r.source = %s AND r.destination = %s AND DATE(s.departure_time) = %s
            """
            buses = self.db.execute_query(query, (date, source, destination, date))
            return True, buses
        except Exception as e:
            return False, f"Search failed: {str(e)}"
    
    def get_bus_details(self, schedule_id):
        try:
            query = """
            SELECT b.bus_name, b.bus_type, r.source, r.destination, 
                   s.departure_time, s.arrival_time, s.fare
            FROM Schedule s
            JOIN Bus b ON s.bus_id = b.bus_id
            JOIN Route r ON s.route_id = r.route_id
            WHERE s.schedule_id = %s
            """
            result = self.db.execute_query(query, (schedule_id,))
            return True, result[0] if result else None
        except Exception as e:
            return False, f"Failed to get bus details: {str(e)}"