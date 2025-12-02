import flet as ft
from models.users import UserModel

class LoginView:
    def __init__(self, page):
        self.page = page
        self.current_user = None
        self.create_beautiful_login_ui()
    
    def create_beautiful_login_ui(self):
        # Create form fields
        self.username_field = ft.TextField(
            label="Username",
            width=350,
            height=50,
            autofocus=True,
            on_submit=self.login,
            prefix_icon=ft.Icons.PERSON,
            border_radius=10,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=ft.Colors.WHITE),
            label_style=ft.TextStyle(color=ft.Colors.WHITE70)
        )
        
        self.password_field = ft.TextField(
            label="Password",
            password=True,
            can_reveal_password=True,
            width=350,
            height=50,
            on_submit=self.login,
            prefix_icon=ft.Icons.LOCK,
            border_radius=10,
            focused_border_color=ft.Colors.BLUE,
            text_style=ft.TextStyle(color=ft.Colors.WHITE),
            label_style=ft.TextStyle(color=ft.Colors.WHITE70)
        )
        
        # Create beautiful login button
        self.login_button = ft.ElevatedButton(
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.LOGIN, color=ft.Colors.WHITE),
                    ft.Text("LOGIN", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10
            ),
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.BLUE_600,
                elevation=5,
                shadow_color=ft.Colors.BLUE_900,
                shape=ft.RoundedRectangleBorder(radius=25),
                padding=ft.padding.symmetric(20, 30)
            ),
            on_click=self.login,
            width=350,
            height=50
        )
        
        # Error message
        self.error_text = ft.Text(
            "",
            color=ft.Colors.RED_400,
            size=12,
            text_align=ft.TextAlign.CENTER
        )
        
        # Create beautiful login card
        self.login_card = ft.Container(
            content=ft.Column(
                [
                    # Logo/Icon
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.TRAIN,
                            size=80,
                            color=ft.Colors.WHITE
                        ),
                        width=120,
                        height=120,
                        bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
                        border_radius=60,
                        alignment=ft.alignment.center,
                        margin=ft.margin.only(bottom=20)
                    ),
                    
                    # Title
                    ft.Text(
                        "Railway Management",
                        size=32,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.Container(
                        content=ft.Text(
                            "Welcome Back!",
                            size=16,
                            color=ft.Colors.WHITE70,
                            text_align=ft.TextAlign.CENTER
                        ),
                        margin=ft.margin.only(bottom=30)
                    ),
                    
                    # Form fields
                    self.username_field,
                    self.password_field,
                    
                    # Login button
                    self.login_button,
                    
                    # Error message
                    self.error_text,
                    
                    # Divider
                    ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                    
                    # Security badge
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Icon(ft.Icons.SHIELD, color=ft.Colors.GREEN_400, size=16),
                                ft.Text("Secure Login", size=10, color=ft.Colors.WHITE70),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=5
                        )
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                scroll=ft.ScrollMode.AUTO
            ),
            width=450,
            height=650,
            padding=40,
            bgcolor=ft.Colors.with_opacity(0.9, ft.Colors.GREY_900),
            border_radius=20,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=20,
                color=ft.Colors.with_opacity(0.3, ft.Colors.BLUE_GREY_900),
                offset=ft.Offset(0, 10)
            )
        )
        
        # Create black background
        self.background = ft.Container(
            width=1000,
            height=800,
            bgcolor=ft.Colors.BLACK,
            alignment=ft.alignment.center,
            expand=True
        )
        
        # Main content
        self.content = ft.Stack(
            [
                self.background,
                ft.Container(
                    content=self.login_card,
                    alignment=ft.alignment.center,
                    expand=True
                )
            ],
            expand=True
        )
    
    def login(self, e=None):
        """Handle login with beautiful effects"""
        username = self.username_field.value
        password = self.password_field.value
        
        if not username or not password:
            self.error_text.value = "⚠️ Please enter both username and password"
            self.page.update()
            return
        
        try:
            user = UserModel.authenticate_user(username, password)
            if user:
                self.current_user = dict(user)
                self.error_text.value = ""
                
                # Success effect - button color change
                self.login_button.style.bgcolor = ft.Colors.GREEN_600
                self.page.update()
                
                # Navigate to main application
                self.page.go("/main")
            else:
                self.error_text.value = "❌ Invalid username or password"
                # Error effect - button shake
                self.login_button.style.bgcolor = ft.Colors.RED_600
                self.page.update()
                # Reset button color after a moment
                self.page.set_timeout(lambda: setattr(self.login_button.style, 'bgcolor', ft.Colors.BLUE_600), 500)
                self.page.update()
        except Exception as ex:
            self.error_text.value = f"❌ Login error: {str(ex)}"
            self.page.update()
    
    def logout(self):
        """Handle logout"""
        self.current_user = None
        self.username_field.value = ""
        self.password_field.value = ""
        self.error_text.value = ""
        self.login_button.style.bgcolor = ft.Colors.BLUE_600
        self.page.update()
    
    def get_current_user(self):
        """Get current logged in user"""
        return self.current_user
    
    def get_view(self):
        """Get the login view"""
        return ft.View(
            "/",
            [self.content],
            padding=0,
            bgcolor=ft.Colors.BLACK
        )
