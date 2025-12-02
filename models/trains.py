from database import execute_query, fetch_all, fetch_one

class TrainModel:
    @staticmethod
    def create_train(name, source, destination, departure_time, arrival_time, seats, price):
        """Create a new train"""
        query = """
        INSERT INTO trains (name, source, destination, departure_time, arrival_time, seats, price)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        return execute_query(query, (name, source, destination, departure_time, arrival_time, seats, price))
    
    @staticmethod
    def get_all_trains():
        """Get all trains"""
        query = "SELECT * FROM trains ORDER BY name"
        return fetch_all(query)
    
    @staticmethod
    def get_train_by_id(train_id):
        """Get train by ID"""
        query = "SELECT * FROM trains WHERE train_id = ?"
        return fetch_one(query, (train_id,))
    
    @staticmethod
    def update_train(train_id, name, source, destination, departure_time, arrival_time, seats, price):
        """Update train details"""
        query = """
        UPDATE trains 
        SET name = ?, source = ?, destination = ?, departure_time = ?, arrival_time = ?, seats = ?, price = ?
        WHERE train_id = ?
        """
        execute_query(query, (name, source, destination, departure_time, arrival_time, seats, price, train_id))
    
    @staticmethod
    def delete_train(train_id):
        """Delete a train"""
        query = "DELETE FROM trains WHERE train_id = ?"
        execute_query(query, (train_id,))
    
    @staticmethod
    def search_trains(source, destination, journey_date):
        """Search trains by route"""
        query = """
        SELECT * FROM trains 
        WHERE source = ? AND destination = ? AND seats > 0
        ORDER BY departure_time
        """
        return fetch_all(query, (source, destination))
    
    @staticmethod
    def update_seats(train_id, seats_change):
        """Update train seats (increment or decrement)"""
        query = "UPDATE trains SET seats = seats + ? WHERE train_id = ?"
        execute_query(query, (seats_change, train_id))
    
    @staticmethod
    def get_train_seats(train_id):
        """Get available seats for a train"""
        query = "SELECT seats FROM trains WHERE train_id = ?"
        result = fetch_one(query, (train_id,))
        return result['seats'] if result else 0
