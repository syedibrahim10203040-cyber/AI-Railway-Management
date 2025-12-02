#!/usr/bin/env python3
"""
🚀 Railway Management System - All-in-One Desktop & Web Application
"""

import flet as ft
import sys
import subprocess
import os
from database import create_tables
from ui.login_ui import LoginView
from ui.dashboard import DashboardView
from ui.trains_ui import TrainsView
from ui.passengers_ui import PassengersView
from ui.booking_ui import BookingView
from ui.users_ui import UsersView

class RailwayManagementApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Railway Management System"
        
        # Initialize database
        create_tables()
        
        # Create views
        self.login_view = LoginView(page)
        self.current_view = None
        
        # Setup routing
        self.setup_routing()
        
        # Start with login
        self.page.go("/")
    
    def setup_routing(self):
        def route_handler(route):
            if hasattr(route, 'data'):
                route = route.data
            
            if route == "/":
                self.page.views.clear()
                self.page.views.append(self.login_view.get_view())
                self.current_view = "login"
            
            elif route == "/main":
                current_user = self.login_view.get_current_user()
                if current_user:
                    self.show_main_interface()
                else:
                    self.page.go("/")
            
            elif route in ["/dashboard", "/trains", "/passengers", "/booking", "/users"]:
                current_user = self.login_view.get_current_user()
                if current_user:
                    self.show_main_interface(route)
                else:
                    self.page.go("/")
            
            self.page.update()
        
        self.page.on_route_change = route_handler
        self.page.on_view_pop = lambda _: self.page.go("/")
    
    def show_main_interface(self, target_route="/dashboard"):
        current_user = self.login_view.get_current_user()
        
        if not current_user:
            self.page.go("/")
            return
        
        # Clear views
        self.page.views.clear()
        
        # Create main interface
        self.dashboard_view = DashboardView(self.page, current_user)
        self.trains_view = TrainsView(self.page)
        self.passengers_view = PassengersView(self.page)
        self.booking_view = BookingView(self.page)
        self.users_view = UsersView(self.page)
        
        # Navigation rail
        destinations = []
        if current_user['role'] in ['admin', 'staff']:
            destinations = ["dashboard", "trains", "passengers", "booking"]
            if current_user['role'] == 'admin':
                destinations.append("users")
        else:
            destinations = ["dashboard"]
        
        nav_items = [
            ft.NavigationRailDestination(
                icon=ft.Icons.HOME,
                selected_icon=ft.Icons.HOME,
                label="Dashboard"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.TRAIN,
                selected_icon=ft.Icons.TRAIN,
                label="Trains"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.PERSON,
                selected_icon=ft.Icons.PERSON,
                label="Passengers"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.BOOK,
                selected_icon=ft.Icons.BOOK,
                label="Bookings"
            ),
        ]
        
        if current_user['role'] == 'admin':
            nav_items.append(
                ft.NavigationRailDestination(
                    icon=ft.Icons.GROUP,
                    selected_icon=ft.Icons.GROUP,
                    label="Users"
                )
            )
        
        nav_items.append(
            ft.NavigationRailDestination(
                icon=ft.Icons.LOGOUT,
                selected_icon=ft.Icons.LOGOUT,
                label="Logout"
            )
        )
        
        # Create navigation rail
        nav_rail = ft.NavigationRail(
            destinations=nav_items,
            selected_index=0,
            on_change=self.handle_navigation,
            extended=False,
        )
        
        # Content area
        content_area = ft.Container(
            content=self.dashboard_view.content,
            expand=True,
        )
        
        # Main layout
        main_layout = ft.Row([
            nav_rail,
            ft.VerticalDivider(width=1),
            content_area,
        ], expand=True)
        
        # Add main view
        self.page.views.append(
            ft.View(
                "/main",
                [main_layout],
                padding=10,
                bgcolor=ft.Colors.GREY_50
            )
        )
        
        # Navigate to specific route if needed
        if target_route != "/dashboard":
            try:
                route_index = destinations.index(target_route.replace("/", ""))
                nav_rail.selected_index = route_index
                # Don't call handle_navigation here, just set the content directly
                if route_index == 0:  # Dashboard
                    content_area.content = self.dashboard_view.content
                elif route_index == 1:  # Trains
                    content_area.content = self.trains_view.content
                elif route_index == 2:  # Passengers
                    content_area.content = self.passengers_view.content
                elif route_index == 3:  # Bookings
                    content_area.content = self.booking_view.content
                elif route_index == 4 and current_user['role'] == 'admin':  # Users
                    content_area.content = self.users_view.content
                self.page.update()
            except (ValueError, IndexError):
                pass  # Keep default dashboard view
    
    def handle_navigation(self, e):
        current_user = self.login_view.get_current_user()
        
        destinations = []
        if current_user['role'] in ['admin', 'staff']:
            destinations = ["dashboard", "trains", "passengers", "booking"]
            if current_user['role'] == 'admin':
                destinations.append("users")
        else:
            destinations = ["dashboard"]
        
        logout_index = len(destinations)
        
        if e.control.selected_index == logout_index:
            self.logout()
        elif e.control.selected_index < len(destinations):
            # Get the current view's content area and update it
            if hasattr(self, 'page') and len(self.page.views) > 0:
                current_view = self.page.views[-1]
                if hasattr(current_view, 'controls') and len(current_view.controls) > 0:
                    main_layout = current_view.controls[0]
                    if hasattr(main_layout, 'controls') and len(main_layout.controls) > 2:
                        content_area = main_layout.controls[2]  # The content area
                        
                        # Update content based on selection
                        if e.control.selected_index == 0:  # Dashboard
                            content_area.content = self.dashboard_view.content
                        elif e.control.selected_index == 1:  # Trains
                            content_area.content = self.trains_view.content
                        elif e.control.selected_index == 2:  # Passengers
                            content_area.content = self.passengers_view.content
                        elif e.control.selected_index == 3:  # Bookings
                            content_area.content = self.booking_view.content
                        elif e.control.selected_index == 4 and current_user['role'] == 'admin':  # Users
                            content_area.content = self.users_view.content
                        
                        self.page.update()
    
    def logout(self):
        self.login_view.logout()
        self.page.go("/")

def main(page: ft.Page):
    """Main application entry point"""
    app = RailwayManagementApp(page)

def show_mode_selector(page):
    """Interactive mode selector UI"""
    def close_dlg(e):
        page.dialog.open = False
        page.update()
    
    def launch_desktop(e):
        page.dialog.open = False
        page.update()
        print("🖥️ Launching Desktop Mode...")
        # Restart in desktop mode
        os.execv(sys.executable, [sys.executable] + sys.argv + ["--desktop"])
    
    def launch_web(e):
        page.dialog.open = False
        page.update()
        print("🌐 Launching Web Mode...")
        # Restart in web mode
        os.execv(sys.executable, [sys.executable] + sys.argv + ["--web"])
    
    def show_help(e):
        help_text = """
🚀 Railway Management System - Help

MODES:
• Desktop Mode: Native desktop application with better performance
• Web Mode: Browser-based application for easy sharing

LOGIN CREDENTIALS:
• Admin: admin / admin123
• Staff: staff1 / staff123, staff2 / staff123  
• Passenger: passenger1 / pass123, passenger2 / pass123

FEATURES:
• Beautiful gradient dashboard
• Monthly revenue chart
• Train, Passenger, Booking, User management
• Interactive hover effects
• Sample data included
"""
        
        help_dialog = ft.AlertDialog(
            title=ft.Text("📖 Help & Documentation"),
            content=ft.Text(help_text),
            actions=[
                ft.TextButton("OK", on_click=close_dlg),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        
        page.dialog = help_dialog
        help_dialog.open = True
        page.update()
    
    # Create mode selector dialog
    dlg = ft.AlertDialog(
        title=ft.Text("🚀 Railway Management System", size=24, weight=ft.FontWeight.BOLD),
        content=ft.Column([
            ft.Text("Choose your preferred mode:", size=16, weight=ft.FontWeight.BOLD),
            ft.Container(height=10),
            ft.ElevatedButton(
                "🖥️ Desktop Mode",
                icon=ft.Icons.COMPUTER,
                style=ft.ButtonStyle(
                    color=ft.Colors.WHITE,
                    bgcolor=ft.Colors.BLUE_600,
                    padding=ft.padding.symmetric(20, 30)
                ),
                on_click=launch_desktop,
                width=300,
                height=50
            ),
            ft.Container(height=10),
            ft.ElevatedButton(
                "🌐 Web Mode",
                icon=ft.Icons.WEB,
                style=ft.ButtonStyle(
                    color=ft.Colors.WHITE,
                    bgcolor=ft.Colors.GREEN_600,
                    padding=ft.padding.symmetric(20, 30)
                ),
                on_click=launch_web,
                width=300,
                height=50
            ),
            ft.Container(height=10),
            ft.TextButton(
                "📖 Help & Documentation",
                icon=ft.Icons.HELP_OUTLINE,
                on_click=show_help,
                width=300,
                height=40
            ),
            ft.Container(height=10),
            ft.Text("Or use command line arguments:", size=12, color=ft.Colors.GREY_600),
            ft.Text("• python railway_management.py --desktop", size=11, color=ft.Colors.GREY_500),
            ft.Text("• python railway_management.py --web", size=11, color=ft.Colors.GREY_500),
        ], tight=True, scroll=ft.ScrollMode.AUTO),
        actions=[
            ft.TextButton("Cancel", on_click=close_dlg),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    
    return dlg

def start_with_selector():
    """Start application with mode selector"""
    def page_loaded(page: ft.Page):
        page.title = "Railway Management System"
        # Window properties not available in web mode
        
        # Show mode selector dialog
        dlg = show_mode_selector(page)
        page.dialog = dlg
        dlg.open = True
        page.update()
    
    ft.app(target=page_loaded)

# Main execution logic
if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--web":
            print("🌐 Starting Railway Management System in Web Mode...")
            print("📱 The application will open in your default web browser")
            print("🔗 URL: http://localhost:8000")
            print("🎯 Login: admin / admin123")
            print("\n🚀 Launching web server...")
            ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8000)
        elif sys.argv[1] == "--desktop":
            print("🖥️ Starting Railway Management System in Desktop Mode...")
            print("🎯 Login: admin / admin123")
            print("\n🚀 Launching desktop application...")
            ft.app(target=main, view=ft.AppView.FLET_APP)
        elif sys.argv[1] == "--help":
            print("""
🚀 Railway Management System - All-in-One Application

USAGE:
    python railway_management.py [OPTION]

OPTIONS:
    --desktop    Run in desktop mode (native application)
    --web        Run in web mode (browser-based)
    --help       Show this help message
    (no args)   Show interactive mode selector

LOGIN CREDENTIALIALS:
    Admin: admin / admin123
    Staff: staff1 / staff123, staff2 / staff123
    Passenger: passenger1 / pass123, passenger2 / pass123

FEATURES:
    • Beautiful gradient dashboard
    • Monthly revenue chart
    • Train, Passenger, Booking, User management
    • Interactive hover effects
    • Sample data included
    • Both desktop and web modes

EXAMPLES:
    python railway_management.py          # Show mode selector
    python railway_management.py --desktop # Launch desktop mode
    python railway_management.py --web     # Launch web mode
    python railway_management.py --help    # Show help
            """)
        else:
            print("❌ Invalid argument. Use --web, --desktop, or --help")
            print("💡 Run without arguments to see the interactive mode selector")
    else:
        # Default to interactive mode selector
        print("🚀 Railway Management System - All-in-One Application")
        print("💡 Use --web or --desktop for direct launch")
        start_with_selector()
