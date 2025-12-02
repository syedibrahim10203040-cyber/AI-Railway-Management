import flet as ft
from models.trains import TrainModel

class TrainsView:
    def __init__(self, page):
        self.page = page
        self.trains_table = None
        self.editing_train_id = None
        self.create_trains_ui()
    
    def create_trains_ui(self):
        # Light mode colors
        label_color = ft.Colors.GREY_700
        text_color = ft.Colors.BLACK
        fill_color = ft.Colors.WHITE
        form_bg = ft.Colors.WHITE
        table_border = ft.Colors.GREY_300
        table_bg = ft.Colors.WHITE
        title_color = ft.Colors.GREY_800
        divider_color = ft.Colors.GREY_300
        form_border = ft.border.all(1, ft.Colors.GREY_300)
        field_border = ft.border.all(1, ft.Colors.GREY_300)
        
        # Create form fields (always visible)
        self.name_field = ft.TextField(
            label="Train Name",
            width=350,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border
        )
        
        self.source_field = ft.TextField(
            label="Source Station",
            width=350,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border
        )
        
        self.destination_field = ft.TextField(
            label="Destination Station",
            width=350,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border
        )
        
        self.departure_field = ft.TextField(
            label="Departure Time",
            width=350,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border,
            helper_text="HH:MM format"
        )
        
        self.arrival_field = ft.TextField(
            label="Arrival Time",
            width=350,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border,
            helper_text="HH:MM format"
        )
        
        self.seats_field = ft.TextField(
            label="Total Seats",
            keyboard_type=ft.KeyboardType.NUMBER,
            width=170,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border
        )
        
        self.price_field = ft.TextField(
            label="Price per Seat",
            keyboard_type=ft.KeyboardType.NUMBER,
            width=170,
            height=50,
            text_size=14,
            label_style=ft.TextStyle(size=12, color=label_color),
            border_radius=8,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=text_color),
            border=field_border,
            prefix_text="$"
        )
        
        # Store button references
        self.add_train_button = ft.ElevatedButton(
            "Add Train",
            icon=ft.Icons.ADD,
            on_click=self.save_train,
            bgcolor=ft.Colors.BLUE,
            color=ft.Colors.WHITE
        )
        
        self.update_train_button = ft.ElevatedButton(
            "Update Train",
            icon=ft.Icons.UPDATE,
            on_click=self.save_train,
            bgcolor=ft.Colors.GREEN,
            color=ft.Colors.WHITE,
            visible=False
        )
        
        self.cancel_edit_button = ft.ElevatedButton(
            "Cancel Edit",
            icon=ft.Icons.CANCEL,
            on_click=self.cancel_edit,
            bgcolor=ft.Colors.RED,
            color=ft.Colors.WHITE,
            visible=False
        )
        
        # Form section
        self.form_section = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text("Train Management", size=20, weight=ft.FontWeight.BOLD, color=title_color),
                    ft.ElevatedButton(
                        "Clear Form",
                        icon=ft.Icons.CLEAR,
                        on_click=self.clear_form,
                        bgcolor=ft.Colors.ORANGE
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(color=divider_color),
                ft.Row([
                    self.name_field,
                    self.source_field,
                ], spacing=20),
                ft.Row([
                    self.destination_field,
                    self.departure_field,
                    self.arrival_field,
                ], spacing=20),
                ft.Row([
                    self.seats_field,
                    self.price_field,
                ], spacing=20),
                ft.Row([
                    self.add_train_button,
                    self.update_train_button,
                    self.cancel_edit_button,
                ], spacing=10),
            ], spacing=15),
            padding=20,
            bgcolor=form_bg,
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=5, spread_radius=1, color=ft.Colors.GREY_300),
            border=form_border
        )
        
        # Initialize empty table
        self.trains_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Name", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Source", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Destination", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Departure", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Arrival", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Seats", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Price", weight=ft.FontWeight.BOLD, color=title_color)),
                ft.DataColumn(ft.Text("Actions", weight=ft.FontWeight.BOLD, color=title_color)),
            ],
            rows=[],
            border=ft.border.all(1, table_border),
            data_row_max_height=35,
        )
        
        # Load actual data
        self.load_trains_table()
        
        # Main content
        self.content = ft.Column([
            self.form_section,
            ft.Container(
                content=self.trains_table,
                padding=10,
                border=ft.border.all(1, table_border),
                border_radius=8,
                bgcolor=table_bg,
            ),
        ], scroll=ft.ScrollMode.AUTO, spacing=20)
    
    def load_trains_table(self):
        """Load trains data into table"""
        trains = TrainModel.get_all_trains()
        
        # Light mode colors for table data
        text_color = ft.Colors.GREY_700
        edit_color = ft.Colors.BLUE
        delete_color = ft.Colors.RED
        
        rows = []
        for train in trains:
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(train['train_id']), color=text_color)),
                        ft.DataCell(ft.Text(train['name'], color=text_color)),
                        ft.DataCell(ft.Text(train['source'], color=text_color)),
                        ft.DataCell(ft.Text(train['destination'], color=text_color)),
                        ft.DataCell(ft.Text(train['departure_time'], color=text_color)),
                        ft.DataCell(ft.Text(train['arrival_time'], color=text_color)),
                        ft.DataCell(ft.Text(str(train['seats']), color=text_color)),
                        ft.DataCell(ft.Text(f"${train['price']:.2f}", color=text_color)),
                        ft.DataCell(
                            ft.Row([
                                ft.IconButton(
                                    ft.Icons.EDIT,
                                    icon_color=edit_color,
                                    on_click=lambda _, t=train: self.edit_train(t)
                                ),
                                ft.IconButton(
                                    ft.Icons.DELETE,
                                    icon_color=delete_color,
                                    on_click=lambda _, t=train: self.delete_train(t)
                                ),
                            ], spacing=5)
                        ),
                    ]
                )
            )
        
        # Update existing table instead of creating new one
        self.trains_table.rows = rows
        self.page.update()
    
    def clear_form(self, e):
        """Clear form fields"""
        self.editing_train_id = None
        self.name_field.value = ""
        self.source_field.value = ""
        self.destination_field.value = ""
        self.departure_field.value = ""
        self.arrival_field.value = ""
        self.seats_field.value = ""
        self.price_field.value = ""
        
        # Reset buttons using references
        self.add_train_button.visible = True   # Add Train
        self.update_train_button.visible = False  # Update Train
        self.cancel_edit_button.visible = False   # Cancel Edit
        
        self.page.update()
    
    def cancel_edit(self, e):
        """Cancel edit mode"""
        self.clear_form(e)
    
    def edit_train(self, train):
        """Edit existing train"""
        self.editing_train_id = train['train_id']
        
        # Fill form fields with train data
        self.name_field.value = train['name']
        self.source_field.value = train['source']
        self.destination_field.value = train['destination']
        self.departure_field.value = train['departure_time']
        self.arrival_field.value = train['arrival_time']
        self.seats_field.value = str(train['seats'])
        self.price_field.value = str(train['price'])
        
        # Update buttons for edit mode using references
        self.add_train_button.visible = False   # Add Train
        self.update_train_button.visible = True    # Update Train
        self.cancel_edit_button.visible = True     # Cancel Edit
        
        self.page.update()
    
    def save_train(self, e):
        """Save train (add or edit)"""
        try:
            # Get data directly from field references
            name = self.name_field.value
            source = self.source_field.value
            destination = self.destination_field.value
            departure_time = self.departure_field.value
            arrival_time = self.arrival_field.value
            seats = self.seats_field.value
            price = self.price_field.value
            
            # Validate required fields
            if not all([name, source, destination, departure_time, arrival_time, seats, price]):
                self.show_error("All fields are required")
                return
            
            # Validate numeric fields
            seats = int(seats)
            price = float(price)
            
            if seats <= 0:
                self.show_error("Seats must be positive")
                return
            
            if price <= 0:
                self.show_error("Price must be positive")
                return
            
            # Perform database operations
            if self.editing_train_id is None:
                # Add new train
                TrainModel.create_train(
                    name, source, destination,
                    departure_time, arrival_time, seats, price
                )
                self.show_success("Train added successfully")
            else:
                # Update existing train
                TrainModel.update_train(
                    self.editing_train_id,
                    name, source, destination,
                    departure_time, arrival_time, seats, price
                )
                self.show_success("Train updated successfully")
            
            # Clear form and reload table
            self.clear_form(e)
            self.load_trains_table()
            
        except ValueError:
            self.show_error("Invalid numeric values")
        except Exception as ex:
            self.show_error(f"Error saving train: {str(ex)}")
    
    def delete_train(self, train):
        """Delete train with simple confirmation"""
        try:
            # Delete directly without dialog
            TrainModel.delete_train(train['train_id'])
            self.show_success(f"Train '{train['name']}' deleted successfully")
            self.load_trains_table()
        except Exception as ex:
            self.show_error(f"Error deleting train: {str(ex)}")
    
    def show_success(self, message):
        """Show success message"""
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor=ft.Colors.GREEN
        )
        self.page.snack_bar.open = True
        self.page.update()
    
    def show_error(self, message):
        """Show error message"""
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor=ft.Colors.RED
        )
        self.page.snack_bar.open = True
        self.page.update()
    
    def get_view(self):
        return ft.View(
            "/trains",
            [self.content],
            padding=20,
            bgcolor=ft.Colors.GREY_50
        )
