from database import execute_query, fetch_all, fetch_one

class PassengerModel:
    @staticmethod
    def create_passenger(name, age, gender, phone, cnic):
        """Create a new passenger"""
        query = """
        INSERT INTO passengers (name, age, gender, phone, cnic)
        VALUES (?, ?, ?, ?, ?)
        """
        return execute_query(query, (name, age, gender, phone, cnic))
    
    @staticmethod
    def get_all_passengers():
        """Get all passengers"""
        query = "SELECT * FROM passengers ORDER BY name"
        return fetch_all(query)
    
    @staticmethod
    def get_passenger_by_id(passenger_id):
        """Get passenger by ID"""
        query = "SELECT * FROM passengers WHERE passenger_id = ?"
        return fetch_one(query, (passenger_id,))
    
    @staticmethod
    def get_passenger_by_cnic(cnic):
        """Get passenger by CNIC"""
        query = "SELECT * FROM passengers WHERE cnic = ?"
        return fetch_one(query, (cnic,))
    
    @staticmethod
    def update_passenger(passenger_id, name, age, gender, phone, cnic):
        """Update passenger details"""
        query = """
        UPDATE passengers 
        SET name = ?, age = ?, gender = ?, phone = ?, cnic = ?
        WHERE passenger_id = ?
        """
        execute_query(query, (name, age, gender, phone, cnic, passenger_id))
    
    @staticmethod
    def delete_passenger(passenger_id):
        """Delete a passenger"""
        query = "DELETE FROM passengers WHERE passenger_id = ?"
        execute_query(query, (passenger_id,))
    
    @staticmethod
    def search_passengers(search_term):
        """Search passengers by name or CNIC"""
        query = """
        SELECT * FROM passengers 
        WHERE name LIKE ? OR cnic LIKE ? OR phone LIKE ?
        ORDER BY name
        """
        search_pattern = f"%{search_term}%"
        return fetch_all(query, (search_pattern, search_pattern, search_pattern))
