import flet as ft
from models.users import UserModel
import hashlib

class UsersView:
    def __init__(self, page):
        self.page = page
        self.editing_user_id = None
        self.create_ui()
    
    def create_ui(self):
        # Form fields
        self.username_field = ft.TextField(label="Username", width=150)
        self.full_name_field = ft.TextField(label="Full Name", width=150)
        self.email_field = ft.TextField(label="Email", width=150)
        self.phone_field = ft.TextField(label="Phone", width=150)
        self.password_field = ft.TextField(label="Password", password=True, width=150)
        self.role_field = ft.Dropdown(
            label="Role",
            width=150,
            options=[ft.dropdown.Option("admin"), ft.dropdown.Option("staff"), ft.dropdown.Option("passenger")]
        )
        
        # Buttons
        self.add_btn = ft.ElevatedButton("Add", on_click=self.add_user)
        self.update_btn = ft.ElevatedButton("Update", on_click=self.update_user, visible=False)
        self.cancel_btn = ft.ElevatedButton("Cancel", on_click=self.cancel_edit, visible=False)
        
        # Search
        self.search_field = ft.TextField(label="Search", width=200, on_change=self.search)
        
        # Table
        self.table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Username")),
                ft.DataColumn(ft.Text("Full Name")),
                ft.DataColumn(ft.Text("Email")),
                ft.DataColumn(ft.Text("Role")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[]
        )
        
        # Load data
        self.load_data()
        
        # Layout
        self.content = ft.Column([
            ft.Text("Users Management", size=20, weight=ft.FontWeight.BOLD),
            ft.Row([self.search_field]),
            ft.Row([self.username_field, self.full_name_field, self.email_field]),
            ft.Row([self.phone_field, self.password_field, self.role_field]),
            ft.Row([self.add_btn, self.update_btn, self.cancel_btn]),
            ft.Container(self.table, border=ft.border.all(1), padding=10),
        ], scroll=ft.ScrollMode.AUTO)
    
    def load_data(self, users=None):
        if users is None:
            users = UserModel.get_all_users()
        
        self.table.rows.clear()
        for user in users:
            self.table.rows.append(
                ft.DataRow([
                    ft.DataCell(ft.Text(str(user['user_id']))),
                    ft.DataCell(ft.Text(user['username'])),
                    ft.DataCell(ft.Text(user['full_name'] or "")),
                    ft.DataCell(ft.Text(user['email'] or "")),
                    ft.DataCell(ft.Text(user['role'])),
                    ft.DataCell(
                        ft.Row([
                            ft.IconButton(ft.Icons.EDIT, on_click=lambda _, u=user: self.edit_user(u)),
                            ft.IconButton(ft.Icons.DELETE, on_click=lambda _, u=user: self.delete_user(u))
                        ])
                    )
                ])
            )
        self.page.update()
    
    def search(self, e):
        search_term = self.search_field.value
        if search_term:
            users = UserModel.search_users(search_term)
        else:
            users = UserModel.get_all_users()
        self.load_data(users)
    
    def add_user(self, e):
        try:
            hashed_password = hashlib.sha256(self.password_field.value.encode()).hexdigest()
            UserModel.create_user(
                self.username_field.value,
                hashed_password,
                self.role_field.value,
                self.full_name_field.value,
                self.email_field.value,
                self.phone_field.value
            )
            self.clear_form()
            self.load_data()
            self.show_message("User added successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def edit_user(self, user):
        self.editing_user_id = user['user_id']
        self.username_field.value = user['username']
        self.full_name_field.value = user['full_name'] or ""
        self.email_field.value = user['email'] or ""
        self.phone_field.value = user['phone'] or ""
        self.password_field.value = ""
        self.role_field.value = user['role']
        
        self.add_btn.visible = False
        self.update_btn.visible = True
        self.cancel_btn.visible = True
        self.page.update()
    
    def update_user(self, e):
        try:
            update_data = {
                'username': self.username_field.value,
                'full_name': self.full_name_field.value,
                'email': self.email_field.value,
                'phone': self.phone_field.value,
                'role': self.role_field.value
            }
            
            if self.password_field.value:
                update_data['password'] = hashlib.sha256(self.password_field.value.encode()).hexdigest()
            
            UserModel.update_user(self.editing_user_id, update_data)
            self.clear_form()
            self.load_data()
            self.show_message("User updated successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def delete_user(self, user):
        try:
            UserModel.delete_user(user['user_id'])
            self.load_data()
            self.show_message("User deleted successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def cancel_edit(self, e):
        self.clear_form()
    
    def clear_form(self):
        self.editing_user_id = None
        self.username_field.value = ""
        self.full_name_field.value = ""
        self.email_field.value = ""
        self.phone_field.value = ""
        self.password_field.value = ""
        self.role_field.value = None
        
        self.add_btn.visible = True
        self.update_btn.visible = False
        self.cancel_btn.visible = False
        self.page.update()
    
    def show_message(self, message, color):
        snack = ft.SnackBar(content=ft.Text(message), bgcolor=color)
        self.page.snack_bar = snack
        snack.open = True
        self.page.update()
    
    def get_view(self):
        return ft.View("/users", [self.content], padding=20)
