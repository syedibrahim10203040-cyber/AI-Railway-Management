from database import execute_query, fetch_all, fetch_one
from models.trains import TrainModel

class BookingModel:
    @staticmethod
    def create_booking(passenger_id, train_id, journey_date, seats_booked):
        """Create a new booking"""
        # Get train details for price calculation
        train = TrainModel.get_train_by_id(train_id)
        if not train:
            return None
        
        # Check if enough seats are available
        if train['seats'] < seats_booked:
            return None
        
        # Calculate total fare
        total_fare = train['price'] * seats_booked
        
        # Create booking
        query = """
        INSERT INTO bookings (passenger_id, train_id, booking_date, journey_date, seats_booked, total_fare)
        VALUES (?, ?, date('now'), ?, ?, ?)
        """
        booking_id = execute_query(query, (passenger_id, train_id, journey_date, seats_booked, total_fare))
        
        # Update train seats
        TrainModel.update_seats(train_id, -seats_booked)
        
        return booking_id
    
    @staticmethod
    def get_all_bookings():
        """Get all bookings with passenger and train details"""
        query = """
        SELECT b.*, p.name as passenger_name, p.cnic, t.name as train_name, 
               t.source, t.destination, t.departure_time, t.arrival_time
        FROM bookings b
        JOIN passengers p ON b.passenger_id = p.passenger_id
        JOIN trains t ON b.train_id = t.train_id
        ORDER BY b.booking_date DESC, b.booking_id DESC
        """
        return fetch_all(query)
    
    @staticmethod
    def get_booking_by_id(booking_id):
        """Get booking by ID with passenger and train details"""
        query = """
        SELECT b.*, p.name as passenger_name, p.cnic, t.name as train_name, 
               t.source, t.destination, t.departure_time, t.arrival_time
        FROM bookings b
        JOIN passengers p ON b.passenger_id = p.passenger_id
        JOIN trains t ON b.train_id = t.train_id
        WHERE b.booking_id = ?
        """
        return fetch_one(query, (booking_id,))
    
    @staticmethod
    def get_bookings_by_passenger(passenger_id):
        """Get all bookings for a specific passenger"""
        query = """
        SELECT b.*, t.name as train_name, t.source, t.destination, 
               t.departure_time, t.arrival_time
        FROM bookings b
        JOIN trains t ON b.train_id = t.train_id
        WHERE b.passenger_id = ?
        ORDER BY b.journey_date DESC, b.booking_id DESC
        """
        return fetch_all(query, (passenger_id,))
    
    @staticmethod
    def cancel_booking(booking_id):
        """Cancel a booking and restore seats"""
        # Get booking details
        booking = fetch_one("SELECT * FROM bookings WHERE booking_id = ?", (booking_id,))
        if not booking:
            return False
        
        # Update booking status
        execute_query("UPDATE bookings SET status = 'cancelled' WHERE booking_id = ?", (booking_id,))
        
        # Restore train seats
        TrainModel.update_seats(booking['train_id'], booking['seats_booked'])
        
        return True
    
    @staticmethod
    def get_daily_bookings(date):
        """Get bookings for a specific date"""
        query = """
        SELECT b.*, p.name as passenger_name, t.name as train_name
        FROM bookings b
        JOIN passengers p ON b.passenger_id = p.passenger_id
        JOIN trains t ON b.train_id = t.train_id
        WHERE b.booking_date = ? AND b.status = 'confirmed'
        """
        return fetch_all(query, (date,))
    
    @staticmethod
    def get_revenue_summary():
        """Get revenue summary"""
        query = """
        SELECT 
            COUNT(*) as total_bookings,
            SUM(total_fare) as total_revenue,
            COUNT(CASE WHEN status = 'confirmed' THEN 1 END) as confirmed_bookings,
            COUNT(CASE WHEN status = 'cancelled' THEN 1 END) as cancelled_bookings
        FROM bookings
        """
        return fetch_one(query)
    
    @staticmethod
    def search_trains_for_booking(source, destination):
        """Search available trains for booking"""
        query = """
        SELECT * FROM trains 
        WHERE source = ? AND destination = ? AND seats > 0
        ORDER BY departure_time
        """
        return fetch_all(query, (source, destination))
