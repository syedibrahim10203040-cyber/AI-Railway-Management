import flet as ft
from database import fetch_all
from models.trains import TrainModel
from models.passengers import PassengerModel
from models.bookings import BookingModel

class DashboardView:
    def __init__(self, page, current_user=None):
        self.page = page
        self.current_user = current_user
        self.create_dashboard()
    
    def create_dashboard(self):
        # Get statistics
        trains = TrainModel.get_all_trains()
        passengers = PassengerModel.get_all_passengers()
        bookings = BookingModel.get_all_bookings()
        revenue_summary = BookingModel.get_revenue_summary()
        
        # Modern appealing color palette with gradients
        card_bg_color = ft.Colors.WHITE
        text_color = ft.Colors.GREY_700
        title_color = ft.Colors.GREY_800
        primary_color = ft.Colors.BLUE_600
        success_color = ft.Colors.GREEN_600
        warning_color = ft.Colors.ORANGE_600
        danger_color = ft.Colors.RED_600
        info_color = ft.Colors.PURPLE_600
        table_border = ft.Colors.GREY_200
        table_bg = ft.Colors.WHITE
        card_border = ft.border.all(1, ft.Colors.GREY_200)
        
        # Background gradient colors
        bg_gradient_colors = [ft.Colors.BLUE_50, ft.Colors.INDIGO_50, ft.Colors.PURPLE_50]
        
        # Modern stat cards with icons and progress with gradient backgrounds
        self.total_trains_card = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Container(
                            content=ft.Icon(ft.Icons.TRAIN, size=24, color=ft.Colors.WHITE),
                            width=40,
                            height=40,
                            bgcolor=primary_color,
                            border_radius=20,
                            alignment=ft.alignment.center,
                            animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                spread_radius=2,
                                color=ft.Colors.with_opacity(0.3, primary_color),
                                offset=ft.Offset(0, 2)
                            )
                        ),
                        ft.Column([
                            ft.Text("Total Trains", size=14, weight=ft.FontWeight.NORMAL, color=ft.Colors.GREY_500),
                            ft.Text(str(len(trains)), size=28, weight=ft.FontWeight.BOLD, color=primary_color),
                        ], spacing=2),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Container(
                        content=ft.ProgressBar(
                            value=min(len(trains) / 20, 1.0),
                            color=primary_color,
                            bgcolor=ft.Colors.GREY_200,
                        ),
                        margin=ft.margin.only(top=10)
                    )
                ]),
                padding=20,
                width=200,
                height=120,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.BLUE_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.total_trains_card, primary_color, True)
            ),
            elevation=2
        )
        
        self.total_passengers_card = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Container(
                            content=ft.Icon(ft.Icons.PEOPLE, size=24, color=ft.Colors.WHITE),
                            width=40,
                            height=40,
                            bgcolor=success_color,
                            border_radius=20,
                            alignment=ft.alignment.center,
                            animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                spread_radius=2,
                                color=ft.Colors.with_opacity(0.3, success_color),
                                offset=ft.Offset(0, 2)
                            )
                        ),
                        ft.Column([
                            ft.Text("Total Passengers", size=14, weight=ft.FontWeight.NORMAL, color=ft.Colors.GREY_500),
                            ft.Text(str(len(passengers)), size=28, weight=ft.FontWeight.BOLD, color=success_color),
                        ], spacing=2),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Container(
                        content=ft.ProgressBar(
                            value=min(len(passengers) / 100, 1.0),
                            color=success_color,
                            bgcolor=ft.Colors.GREY_200,
                        ),
                        margin=ft.margin.only(top=10)
                    )
                ]),
                padding=20,
                width=200,
                height=120,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.GREEN_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.total_passengers_card, success_color, True)
            ),
            elevation=2
        )
        
        self.total_bookings_card = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Container(
                            content=ft.Icon(ft.Icons.BOOK, size=24, color=ft.Colors.WHITE),
                            width=40,
                            height=40,
                            bgcolor=warning_color,
                            border_radius=20,
                            alignment=ft.alignment.center,
                            animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                spread_radius=2,
                                color=ft.Colors.with_opacity(0.3, warning_color),
                                offset=ft.Offset(0, 2)
                            )
                        ),
                        ft.Column([
                            ft.Text("Total Bookings", size=14, weight=ft.FontWeight.NORMAL, color=ft.Colors.GREY_500),
                            ft.Text(str(len(bookings)), size=28, weight=ft.FontWeight.BOLD, color=warning_color),
                        ], spacing=2),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Container(
                        content=ft.ProgressBar(
                            value=min(len(bookings) / 50, 1.0),
                            color=warning_color,
                            bgcolor=ft.Colors.GREY_200,
                        ),
                        margin=ft.margin.only(top=10)
                    )
                ]),
                padding=20,
                width=200,
                height=120,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.ORANGE_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.total_bookings_card, warning_color, True)
            ),
            elevation=2
        )
        
        self.total_revenue_card = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Container(
                            content=ft.Icon(ft.Icons.MONETIZATION_ON, size=24, color=ft.Colors.WHITE),
                            width=40,
                            height=40,
                            bgcolor=info_color,
                            border_radius=20,
                            alignment=ft.alignment.center,
                            animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                spread_radius=2,
                                color=ft.Colors.with_opacity(0.3, info_color),
                                offset=ft.Offset(0, 2)
                            )
                        ),
                        ft.Column([
                            ft.Text("Total Revenue", size=14, weight=ft.FontWeight.NORMAL, color=ft.Colors.GREY_500),
                            ft.Text(f"${revenue_summary['total_revenue']:.0f}", size=28, weight=ft.FontWeight.BOLD, color=info_color),
                        ], spacing=2),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Container(
                        content=ft.ProgressBar(
                            value=min(revenue_summary['total_revenue'] / 10000, 1.0),
                            color=info_color,
                            bgcolor=ft.Colors.GREY_200,
                        ),
                        margin=ft.margin.only(top=10)
                    )
                ]),
                padding=20,
                width=200,
                height=120,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.PURPLE_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.total_revenue_card, info_color, True)
            ),
            elevation=2
        )
        
        # Create a simple and visible bar chart
        self.chart_container = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Text("Monthly Revenue Overview", size=18, weight=ft.FontWeight.BOLD, color=title_color),
                    ft.Container(
                        content=ft.Row([
                            # Simple bar chart with solid colors
                            ft.Column([
                                ft.Text("Jan", size=12, color=ft.Colors.GREY_600, text_align=ft.TextAlign.CENTER),
                                ft.Container(
                                    height=100,
                                    width=50,
                                    bgcolor=primary_color,
                                    border_radius=4,
                                    margin=ft.margin.only(top=5)
                                ),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                            ft.Column([
                                ft.Text("Feb", size=12, color=ft.Colors.GREY_600, text_align=ft.TextAlign.CENTER),
                                ft.Container(
                                    height=100,
                                    width=50,
                                    bgcolor=success_color,
                                    border_radius=4,
                                    margin=ft.margin.only(top=5)
                                ),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                            ft.Column([
                                ft.Text("Mar", size=12, color=ft.Colors.GREY_600, text_align=ft.TextAlign.CENTER),
                                ft.Container(
                                    height=100,
                                    width=50,
                                    bgcolor=warning_color,
                                    border_radius=4,
                                    margin=ft.margin.only(top=5)
                                ),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                            ft.Column([
                                ft.Text("Apr", size=12, color=ft.Colors.GREY_600, text_align=ft.TextAlign.CENTER),
                                ft.Container(
                                    height=100,
                                    width=50,
                                    bgcolor=info_color,
                                    border_radius=4,
                                    margin=ft.margin.only(top=5)
                                ),
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        ], spacing=25, alignment=ft.MainAxisAlignment.SPACE_AROUND),
                        padding=20,
                        margin=ft.margin.only(top=20),
                        bgcolor=ft.Colors.WHITE,
                        border_radius=8,
                        border=ft.border.all(2, ft.Colors.GREY_300)
                    )
                ]),
                padding=20,
                bgcolor=ft.Colors.WHITE,
                border=ft.border.all(2, ft.Colors.GREY_300),
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.chart_container, primary_color, False)
            ),
            elevation=2
        )
        
        # Activity timeline with beautiful gradient
        self.activity_timeline = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Text("Recent Activity Timeline", size=18, weight=ft.FontWeight.BOLD, color=title_color),
                    ft.Column([
                        # Timeline items with enhanced colors
                        ft.Row([
                            ft.Container(
                                content=ft.Icon(ft.Icons.CIRCLE, size=12, color=success_color),
                                width=20,
                                height=20,
                                alignment=ft.alignment.center,
                                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                                shadow=ft.BoxShadow(
                                    blur_radius=8,
                                    spread_radius=1,
                                    color=ft.Colors.with_opacity(0.4, success_color),
                                    offset=ft.Offset(0, 1)
                                )
                            ),
                            ft.Column([
                                ft.Text("New booking created", size=14, weight=ft.FontWeight.NORMAL, color=title_color),
                                ft.Text("Booking #1234 - Express Train", size=12, color=ft.Colors.GREY_500),
                            ], spacing=2),
                            ft.Text("2 mins ago", size=12, color=ft.Colors.GREY_400),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([
                            ft.Container(
                                content=ft.Icon(ft.Icons.CIRCLE, size=12, color=primary_color),
                                width=20,
                                height=20,
                                alignment=ft.alignment.center,
                                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                                shadow=ft.BoxShadow(
                                    blur_radius=8,
                                    spread_radius=1,
                                    color=ft.Colors.with_opacity(0.4, primary_color),
                                    offset=ft.Offset(0, 1)
                                )
                            ),
                            ft.Column([
                                ft.Text("New train added", size=14, weight=ft.FontWeight.NORMAL, color=title_color),
                                ft.Text("Bullet Train - Route A to B", size=12, color=ft.Colors.GREY_500),
                            ], spacing=2),
                            ft.Text("1 hour ago", size=12, color=ft.Colors.GREY_400),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([
                            ft.Container(
                                content=ft.Icon(ft.Icons.CIRCLE, size=12, color=warning_color),
                                width=20,
                                height=20,
                                alignment=ft.alignment.center,
                                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                                shadow=ft.BoxShadow(
                                    blur_radius=8,
                                    spread_radius=1,
                                    color=ft.Colors.with_opacity(0.4, warning_color),
                                    offset=ft.Offset(0, 1)
                                )
                            ),
                            ft.Column([
                                ft.Text("Passenger registered", size=14, weight=ft.FontWeight.NORMAL, color=title_color),
                                ft.Text("John Doe joined the system", size=12, color=ft.Colors.GREY_500),
                            ], spacing=2),
                            ft.Text("3 hours ago", size=12, color=ft.Colors.GREY_400),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ], spacing=15),
                ]),
                padding=20,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.RED_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.activity_timeline, success_color, False)
            ),
            elevation=2
        )
        
        # Quick stats grid with beautiful gradient
        self.quick_stats = ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.Text("Quick Statistics", size=18, weight=ft.FontWeight.BOLD, color=title_color),
                    ft.Row([
                        ft.Column([
                            ft.Text("85%", size=24, weight=ft.FontWeight.BOLD, color=success_color),
                            ft.Text("Seat Occupancy", size=12, color=ft.Colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Column([
                            ft.Text("4.8", size=24, weight=ft.FontWeight.BOLD, color=warning_color),
                            ft.Text("Avg Rating", size=12, color=ft.Colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Column([
                            ft.Text("12", size=24, weight=ft.FontWeight.BOLD, color=primary_color),
                            ft.Text("Active Routes", size=12, color=ft.Colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        ft.Column([
                            ft.Text("98%", size=24, weight=ft.FontWeight.BOLD, color=info_color),
                            ft.Text("On-Time Rate", size=12, color=ft.Colors.GREY_500),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    ], spacing=20, alignment=ft.MainAxisAlignment.SPACE_AROUND),
                ]),
                padding=20,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.WHITE, ft.Colors.BLUE_50]
                ),
                border=card_border,
                border_radius=12,
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                on_hover=lambda e: self.update_card_hover(e, self.quick_stats, primary_color, False)
            ),
            elevation=2
        )
        
        # Load recent activity for table
        self.load_recent_activity()
        
        # Dashboard content with beautiful gradient background
        self.content = ft.Column([
            # Header with welcome message and gradient
            ft.Container(
                content=ft.Column([
                    ft.Text(
                        f"Welcome to Railway Management System, {self.current_user['full_name'] or self.current_user['username']}!",
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=title_color
                    ),
                    ft.Text(
                        "Here's your system overview with beautiful visualizations",
                        size=14,
                        color=ft.Colors.GREY_600
                    ),
                ]),
                padding=20,
                bgcolor=ft.LinearGradient(
                    begin=ft.alignment.top_left,
                    end=ft.alignment.bottom_right,
                    colors=[ft.Colors.BLUE_50, ft.Colors.INDIGO_50]
                ),
                border_radius=12,
                margin=ft.margin.only(bottom=20)
            ),
            
            # Stats row with modern cards
            ft.Row([
                self.total_trains_card,
                self.total_passengers_card,
                self.total_bookings_card,
                self.total_revenue_card,
            ], spacing=20, wrap=True),
            
            # Charts and analytics section
            ft.Row([
                ft.Column([
                    self.chart_container,
                ], expand=2),
                ft.Column([
                    self.quick_stats,
                ], expand=1),
            ], spacing=20),
            
            # Activity timeline
            ft.Container(
                content=self.activity_timeline,
                margin=ft.margin.only(top=20)
            ),
            
            # Recent activity table (simplified)
            ft.Container(
                content=ft.Column([
                    ft.Text("Recent Transactions", size=20, weight=ft.FontWeight.BOLD, color=title_color),
                    ft.Container(
                        content=self.recent_activity_table,
                        padding=15,
                        border=ft.border.all(1, table_border),
                        border_radius=8,
                        bgcolor=table_bg,
                    ),
                ]),
                margin=ft.margin.only(top=30)
            ),
        ], scroll=ft.ScrollMode.AUTO, spacing=20)
    
    def update_card_hover(self, e, card, color, is_stat_card):
        """Update card on hover with beautiful effects"""
        if e.data == "true":  # Mouse entered
            # Elevate the card
            card.elevation = 8
            # Add subtle scale effect
            card.scale = 1.02
            # Add colored shadow
            card.shadow = ft.BoxShadow(
                blur_radius=15,
                spread_radius=2,
                color=ft.Colors.with_opacity(0.3, color),
                offset=ft.Offset(0, 4)
            )
            # Update border color
            card.border = ft.border.all(2, ft.Colors.with_opacity(0.5, color))
        else:  # Mouse left
            # Reset to normal
            card.elevation = 2
            card.scale = 1.0
            card.shadow = ft.BoxShadow(
                blur_radius=5,
                spread_radius=1,
                color=ft.Colors.GREY_300,
                offset=ft.Offset(0, 2)
            )
            card.border = ft.border.all(1, ft.Colors.GREY_200)
        
        self.page.update()
    
    def load_recent_activity(self):
        """Load recent activity data"""
        # Get recent bookings
        recent_bookings = BookingModel.get_all_bookings()[:5]
        
        text_color = ft.Colors.GREY_700
        
        rows = []
        for booking in recent_bookings:
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text("Booking", color=text_color)),
                        ft.DataCell(ft.Text(f"Booking #{booking['booking_id']}", color=text_color)),
                        ft.DataCell(ft.Text(booking['booking_date'], color=text_color)),
                    ]
                )
            )
        
        # Get recent passengers
        recent_passengers = PassengerModel.get_all_passengers()[:3]
        for passenger in recent_passengers:
            rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text("Passenger", color=text_color)),
                        ft.DataCell(ft.Text(passenger['name'], color=text_color)),
                        ft.DataCell(ft.Text("Today", color=text_color)),
                    ]
                )
            )
        
        self.recent_activity_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Type", weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_800)),
                ft.DataColumn(ft.Text("Details", weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_800)),
                ft.DataColumn(ft.Text("Date", weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_800)),
            ],
            rows=rows,
            border=ft.border.all(1, ft.Colors.GREY_200),
            data_row_max_height=35,
        )
    
    def get_view(self):
        return ft.View(
            "/dashboard",
            [self.content],
            padding=25,
            bgcolor=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=[ft.Colors.GREY_50, ft.Colors.BLUE_50, ft.Colors.INDIGO_50]
            )
        )
