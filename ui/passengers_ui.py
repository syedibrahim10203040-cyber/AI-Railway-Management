import flet as ft
from models.passengers import PassengerModel

class PassengersView:
    def __init__(self, page):
        self.page = page
        self.editing_passenger_id = None
        self.create_ui()
    
    def create_ui(self):
        # Form fields
        self.name_field = ft.TextField(label="Name", width=200)
        self.age_field = ft.TextField(label="Age", width=100)
        self.gender_field = ft.Dropdown(
            label="Gender",
            width=150,
            options=[ft.dropdown.Option("Male"), ft.dropdown.Option("Female")]
        )
        self.phone_field = ft.TextField(label="Phone", width=150)
        self.cnic_field = ft.TextField(label="CNIC", width=150)
        
        # Buttons
        self.add_btn = ft.ElevatedButton("Add", on_click=self.add_passenger)
        self.update_btn = ft.ElevatedButton("Update", on_click=self.update_passenger, visible=False)
        self.cancel_btn = ft.ElevatedButton("Cancel", on_click=self.cancel_edit, visible=False)
        
        # Search
        self.search_field = ft.TextField(label="Search", width=200, on_change=self.search)
        
        # Table
        self.table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("Age")),
                ft.DataColumn(ft.Text("Gender")),
                ft.DataColumn(ft.Text("Phone")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[]
        )
        
        # Load data
        self.load_data()
        
        # Layout
        self.content = ft.Column([
            ft.Text("Passengers Management", size=20, weight=ft.FontWeight.BOLD),
            ft.Row([self.search_field]),
            ft.Row([self.name_field, self.age_field, self.gender_field, self.phone_field, self.cnic_field]),
            ft.Row([self.add_btn, self.update_btn, self.cancel_btn]),
            ft.Container(self.table, border=ft.border.all(1), padding=10),
        ], scroll=ft.ScrollMode.AUTO)
    
    def load_data(self, passengers=None):
        if passengers is None:
            passengers = PassengerModel.get_all_passengers()
        
        self.table.rows.clear()
        for passenger in passengers:
            self.table.rows.append(
                ft.DataRow([
                    ft.DataCell(ft.Text(str(passenger['passenger_id']))),
                    ft.DataCell(ft.Text(passenger['name'])),
                    ft.DataCell(ft.Text(str(passenger['age']))),
                    ft.DataCell(ft.Text(passenger['gender'])),
                    ft.DataCell(ft.Text(passenger['phone'] or "")),
                    ft.DataCell(
                        ft.Row([
                            ft.IconButton(ft.Icons.EDIT, on_click=lambda _, p=passenger: self.edit_passenger(p)),
                            ft.IconButton(ft.Icons.DELETE, on_click=lambda _, p=passenger: self.delete_passenger(p))
                        ])
                    )
                ])
            )
        self.page.update()
    
    def search(self, e):
        search_term = self.search_field.value
        if search_term:
            passengers = PassengerModel.search_passengers(search_term)
        else:
            passengers = PassengerModel.get_all_passengers()
        self.load_data(passengers)
    
    def add_passenger(self, e):
        try:
            PassengerModel.create_passenger(
                self.name_field.value,
                int(self.age_field.value),
                self.gender_field.value,
                self.phone_field.value,
                self.cnic_field.value
            )
            self.clear_form()
            self.load_data()
            self.show_message("Passenger added successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def edit_passenger(self, passenger):
        self.editing_passenger_id = passenger['passenger_id']
        self.name_field.value = passenger['name']
        self.age_field.value = str(passenger['age'])
        self.gender_field.value = passenger['gender']
        self.phone_field.value = passenger['phone'] or ""
        self.cnic_field.value = passenger['cnic'] or ""
        
        self.add_btn.visible = False
        self.update_btn.visible = True
        self.cancel_btn.visible = True
        self.page.update()
    
    def update_passenger(self, e):
        try:
            PassengerModel.update_passenger(
                self.editing_passenger_id,
                self.name_field.value,
                int(self.age_field.value),
                self.gender_field.value,
                self.phone_field.value,
                self.cnic_field.value
            )
            self.clear_form()
            self.load_data()
            self.show_message("Passenger updated successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def delete_passenger(self, passenger):
        try:
            PassengerModel.delete_passenger(passenger['passenger_id'])
            self.load_data()
            self.show_message("Passenger deleted successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def cancel_edit(self, e):
        self.clear_form()
    
    def clear_form(self):
        self.editing_passenger_id = None
        self.name_field.value = ""
        self.age_field.value = ""
        self.gender_field.value = None
        self.phone_field.value = ""
        self.cnic_field.value = ""
        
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
        return ft.View("/passengers", [self.content], padding=20)
