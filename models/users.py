import sqlite3
from database import get_connection, execute_query, fetch_all, fetch_one
import hashlib

class UserModel:
    @staticmethod
    def create_user(username, password, role, full_name=None, email=None, phone=None):
        """Create a new user"""
        # Hash password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        query = """
        INSERT INTO users (username, password, role, full_name, email, phone)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        return execute_query(query, (username, hashed_password, role, full_name, email, phone))
    
    @staticmethod
    def authenticate_user(username, password):
        """Authenticate user credentials"""
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        user = fetch_one(query, (username, hashed_password))
        return user
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        query = "SELECT * FROM users WHERE user_id = ?"
        return fetch_one(query, (user_id,))
    
    @staticmethod
    def get_all_users():
        """Get all users (admin only)"""
        query = "SELECT user_id, username, role, full_name, email, phone, created_at FROM users"
        return fetch_all(query)
    
    @staticmethod
    def update_user(user_id, full_name=None, email=None, phone=None):
        """Update user profile"""
        updates = []
        params = []
        
        if full_name is not None:
            updates.append("full_name = ?")
            params.append(full_name)
        if email is not None:
            updates.append("email = ?")
            params.append(email)
        if phone is not None:
            updates.append("phone = ?")
            params.append(phone)
        
        if updates:
            query = f"UPDATE users SET {', '.join(updates)} WHERE user_id = ?"
            params.append(user_id)
            execute_query(query, params)
    
    @staticmethod
    def change_password(user_id, new_password):
        """Change user password"""
        hashed_password = hashlib.sha256(new_password.encode()).hexdigest()
        query = "UPDATE users SET password = ? WHERE user_id = ?"
        execute_query(query, (hashed_password, user_id))
    
    @staticmethod
    def delete_user(user_id):
        """Delete user (admin only)"""
        query = "DELETE FROM users WHERE user_id = ?"
        execute_query(query, (user_id,))
    
    @staticmethod
    def username_exists(username):
        """Check if username already exists"""
        query = "SELECT user_id FROM users WHERE username = ?"
        result = fetch_one(query, (username,))
        return result is not None
