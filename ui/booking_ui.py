import flet as ft
from datetime import datetime
from models.trains import TrainModel
from models.passengers import PassengerModel
from models.bookings import BookingModel

class BookingView:
    def __init__(self, page):
        self.page = page
        self.editing_booking_id = None
        self.create_ui()
    
    def create_ui(self):
        # Form fields
        self.passenger_field = ft.Dropdown(label="Passenger", width=200, options=[])
        self.train_field = ft.Dropdown(label="Train", width=200, options=[], on_change=self.calculate_price)
        self.booking_date_field = ft.TextField(label="Booking Date", value=datetime.now().strftime("%Y-%m-%d"), width=150)
        self.journey_date_field = ft.TextField(label="Journey Date", value=datetime.now().strftime("%Y-%m-%d"), width=150)
        self.seats_field = ft.TextField(label="Seats", value="1", width=100, on_change=self.calculate_price)
        self.price_field = ft.TextField(label="Total Price", read_only=True, width=100, prefix_text="$")
        
        # Buttons
        self.add_btn = ft.ElevatedButton("Add", on_click=self.add_booking)
        self.update_btn = ft.ElevatedButton("Update", on_click=self.update_booking, visible=False)
        self.cancel_btn = ft.ElevatedButton("Cancel", on_click=self.cancel_edit, visible=False)
        
        # Search
        self.search_field = ft.TextField(label="Search", width=200, on_change=self.search)
        
        # Table
        self.table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Passenger")),
                ft.DataColumn(ft.Text("Train")),
                ft.DataColumn(ft.Text("Booking Date")),
                ft.DataColumn(ft.Text("Seats")),
                ft.DataColumn(ft.Text("Price")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[]
        )
        
        # Load dropdown options and data
        self.load_dropdowns()
        self.load_data()
        
        # Layout
        self.content = ft.Column([
            ft.Text("Booking Management", size=20, weight=ft.FontWeight.BOLD),
            ft.Row([self.search_field]),
            ft.Row([self.passenger_field, self.train_field]),
            ft.Row([self.booking_date_field, self.journey_date_field]),
            ft.Row([self.seats_field, self.price_field]),
            ft.Row([self.add_btn, self.update_btn, self.cancel_btn]),
            ft.Container(self.table, border=ft.border.all(1), padding=10),
        ], scroll=ft.ScrollMode.AUTO)
    
    def load_dropdowns(self):
        # Load passengers
        passengers = PassengerModel.get_all_passengers()
        self.passenger_field.options = [
            ft.dropdown.Option(key=str(p['passenger_id']), text=p['name'])
            for p in passengers
        ]
        
        # Load trains
        trains = TrainModel.get_all_trains()
        self.train_field.options = [
            ft.dropdown.Option(key=str(t['train_id']), text=f"{t['name']} - ${t['price']}")
            for t in trains
        ]
        
        self.page.update()
    
    def load_data(self, bookings=None):
        if bookings is None:
            bookings = BookingModel.get_all_bookings()
        
        self.table.rows.clear()
        for booking in bookings:
            passenger = PassengerModel.get_passenger_by_id(booking['passenger_id'])
            train = TrainModel.get_train_by_id(booking['train_id'])
            
            passenger_name = passenger['name'] if passenger else "Unknown"
            train_name = train['name'] if train else "Unknown"
            
            self.table.rows.append(
                ft.DataRow([
                    ft.DataCell(ft.Text(str(booking['booking_id']))),
                    ft.DataCell(ft.Text(passenger_name)),
                    ft.DataCell(ft.Text(train_name)),
                    ft.DataCell(ft.Text(booking['booking_date'])),
                    ft.DataCell(ft.Text(str(booking['seats_booked']))),
                    ft.DataCell(ft.Text(f"${booking['total_fare']:.2f}")),
                    ft.DataCell(
                        ft.Row([
                            ft.IconButton(ft.Icons.EDIT, on_click=lambda _, b=booking: self.edit_booking(b)),
                            ft.IconButton(ft.Icons.DELETE, on_click=lambda _, b=booking: self.delete_booking(b))
                        ])
                    )
                ])
            )
        self.page.update()
    
    def search(self, e):
        search_term = self.search_field.value
        if search_term:
            bookings = BookingModel.search_bookings(search_term)
        else:
            bookings = BookingModel.get_all_bookings()
        self.load_data(bookings)
    
    def calculate_price(self, e):
        try:
            if self.train_field.value and self.seats_field.value:
                train_id = int(self.train_field.value)
                seats = int(self.seats_field.value)
                train = TrainModel.get_train_by_id(train_id)
                if train:
                    total_price = train['price'] * seats
                    self.price_field.value = str(total_price)
        except:
            self.price_field.value = ""
        self.page.update()
    
    def add_booking(self, e):
        try:
            booking_id = BookingModel.create_booking(
                int(self.passenger_field.value),
                int(self.train_field.value),
                self.journey_date_field.value,
                int(self.seats_field.value)
            )
            if booking_id:
                self.clear_form()
                self.load_data()
                self.show_message("Booking added successfully!", ft.Colors.GREEN)
            else:
                self.show_message("Failed to add booking", ft.Colors.RED)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def edit_booking(self, booking):
        self.editing_booking_id = booking['booking_id']
        self.passenger_field.value = str(booking['passenger_id'])
        self.train_field.value = str(booking['train_id'])
        self.booking_date_field.value = booking['booking_date']
        self.journey_date_field.value = booking['journey_date']
        self.seats_field.value = str(booking['seats_booked'])
        self.price_field.value = str(booking['total_fare'])
        
        self.add_btn.visible = False
        self.update_btn.visible = True
        self.cancel_btn.visible = True
        self.page.update()
    
    def update_booking(self, e):
        try:
            BookingModel.update_booking(
                self.editing_booking_id,
                int(self.passenger_field.value),
                int(self.train_field.value),
                self.booking_date_field.value,
                self.journey_date_field.value,
                int(self.seats_field.value),
                float(self.price_field.value)
            )
            self.clear_form()
            self.load_data()
            self.show_message("Booking updated successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def delete_booking(self, booking):
        try:
            BookingModel.delete_booking(booking['booking_id'])
            self.load_data()
            self.show_message("Booking deleted successfully!", ft.Colors.GREEN)
        except Exception as ex:
            self.show_message(f"Error: {ex}", ft.Colors.RED)
    
    def cancel_edit(self, e):
        self.clear_form()
    
    def clear_form(self):
        self.editing_booking_id = None
        self.passenger_field.value = None
        self.train_field.value = None
        self.booking_date_field.value = datetime.now().strftime("%Y-%m-%d")
        self.journey_date_field.value = datetime.now().strftime("%Y-%m-%d")
        self.seats_field.value = "1"
        self.price_field.value = ""
        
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
        return ft.View("/booking", [self.content], padding=20)
