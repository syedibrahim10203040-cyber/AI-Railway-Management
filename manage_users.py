#!/usr/bin/env python3
"""
User Management Script
Shows current users and allows adding new accounts
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.users import UserModel
import hashlib

def show_current_users():
    """Display all current users in the database"""
    print("🔍 Current Users in Database:")
    print("=" * 60)
    
    users = UserModel.get_all_users()
    if not users:
        print("❌ No users found in database!")
        return
    
    print(f"{'ID':<5} {'Username':<15} {'Role':<12} {'Full Name':<20} {'Email':<25}")
    print("-" * 85)
    
    for user in users:
        print(f"{user['user_id']:<5} {user['username']:<15} {user['role']:<12} "
              f"{user['full_name'] or 'N/A':<20} {user['email'] or 'N/A':<25}")
    
    print(f"\n📊 Total Users: {len(users)}")

def add_sample_users():
    """Add additional sample users for testing"""
    print("\n➕ Adding Additional Sample Users...")
    
    # Additional users to add
    new_users = [
        # More staff accounts
        {
            'username': 'manager1',
            'password': 'manager123',
            'role': 'staff',
            'full_name': 'John Manager',
            'email': 'manager1@railway.com',
            'phone': '555-0101'
        },
        {
            'username': 'supervisor1',
            'password': 'super123',
            'role': 'staff',
            'full_name': 'Sarah Supervisor',
            'email': 'supervisor1@railway.com',
            'phone': '555-0102'
        },
        # More passenger accounts
        {
            'username': 'passenger3',
            'password': 'pass123',
            'role': 'passenger',
            'full_name': 'Mike Johnson',
            'email': 'mike.j@email.com',
            'phone': '555-0201'
        },
        {
            'username': 'passenger4',
            'password': 'pass123',
            'role': 'passenger',
            'full_name': 'Emily Davis',
            'email': 'emily.d@email.com',
            'phone': '555-0202'
        },
        {
            'username': 'passenger5',
            'password': 'pass123',
            'role': 'passenger',
            'full_name': 'Robert Wilson',
            'email': 'robert.w@email.com',
            'phone': '555-0203'
        },
        # Additional admin account
        {
            'username': 'superadmin',
            'password': 'admin123',
            'role': 'admin',
            'full_name': 'Super Administrator',
            'email': 'superadmin@railway.com',
            'phone': '555-0301'
        }
    ]
    
    added_count = 0
    for user_data in new_users:
        try:
            # Check if user already exists
            existing_users = UserModel.get_all_users()
            if any(u['username'] == user_data['username'] for u in existing_users):
                print(f"⚠️  User '{user_data['username']}' already exists, skipping...")
                continue
            
            # Hash password
            hashed_password = hashlib.sha256(user_data['password'].encode()).hexdigest()
            
            # Create user
            UserModel.create_user(
                username=user_data['username'],
                password=hashed_password,
                role=user_data['role'],
                full_name=user_data['full_name'],
                email=user_data['email'],
                phone=user_data['phone']
            )
            
            print(f"✅ Added user: {user_data['username']} ({user_data['role']})")
            added_count += 1
            
        except Exception as e:
            print(f"❌ Error adding user {user_data['username']}: {e}")
    
    print(f"\n🎉 Successfully added {added_count} new users!")

def show_role_permissions():
    """Display what each role can access"""
    print("\n🎯 User Role Permissions:")
    print("=" * 50)
    
    permissions = {
        'admin': {
            'Dashboard': '✅ Full access with statistics',
            'Trains': '✅ Full CRUD operations',
            'Passengers': '✅ Full CRUD operations', 
            'Bookings': '✅ Full CRUD operations',
            'Users': '✅ User management (admin only)'
        },
        'staff': {
            'Dashboard': '✅ Full access with statistics',
            'Trains': '✅ Full CRUD operations',
            'Passengers': '✅ Full CRUD operations',
            'Bookings': '✅ Full CRUD operations',
            'Users': '❌ Not accessible'
        },
        'passenger': {
            'Dashboard': '✅ Limited view only',
            'Trains': '❌ Not accessible',
            'Passengers': '❌ Not accessible',
            'Bookings': '❌ Not accessible',
            'Users': '❌ Not accessible'
        }
    }
    
    for role, features in permissions.items():
        print(f"\n👤 {role.upper()} ROLE:")
        for feature, access in features.items():
            print(f"   {feature:<12}: {access}")

def show_testing_guide():
    """Show how to test different user perspectives"""
    print("\n🧪 Testing Guide - How to Test Different Perspectives:")
    print("=" * 65)
    
    print("\n1️⃣  **ADMIN PERSPECTIVE**")
    print("   Login: admin / admin123")
    print("   Login: superadmin / admin123")
    print("   📋 You'll see: Dashboard, Trains, Passengers, Bookings, Users")
    print("   🎯 Test: Create, edit, delete trains, passengers, bookings, and users")
    
    print("\n2️⃣  **STAFF PERSPECTIVE**")
    print("   Login: staff1 / staff123")
    print("   Login: staff2 / staff123")
    print("   Login: manager1 / manager123")
    print("   Login: supervisor1 / super123")
    print("   📋 You'll see: Dashboard, Trains, Passengers, Bookings")
    print("   🎯 Test: Create, edit, delete trains, passengers, bookings")
    print("   ❌ Note: Users tab will be hidden")
    
    print("\n3️⃣  **PASSENGER PERSPECTIVE**")
    print("   Login: passenger1 / pass123")
    print("   Login: passenger2 / pass123")
    print("   Login: passenger3 / pass123")
    print("   Login: passenger4 / pass123")
    print("   Login: passenger5 / pass123")
    print("   📋 You'll see: Dashboard only")
    print("   🎯 Test: View dashboard with limited information")
    print("   ❌ Note: All other tabs will be hidden")
    
    print("\n🌐 **WEB MODE TESTING**")
    print("   Run: python railway_management.py --web")
    print("   Test the same accounts in web browser")
    
    print("\n📱 **DESKTOP MODE TESTING**")
    print("   Run: python railway_management.py --desktop")
    print("   Test the same accounts in desktop app")

def main():
    """Main menu"""
    print("🚀 Railway Management System - User Management")
    print("=" * 50)
    
    while True:
        print("\n📋 Options:")
        print("1. Show current users")
        print("2. Add sample users")
        print("3. Show role permissions")
        print("4. Show testing guide")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            show_current_users()
        elif choice == '2':
            add_sample_users()
            show_current_users()
        elif choice == '3':
            show_role_permissions()
        elif choice == '4':
            show_testing_guide()
        elif choice == '5':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
