from textual.app import ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Static, Button, Input, Label
from api.user.auth import Auth


class Login(Container):
    
    def compose(self) -> ComposeResult:
        with Container(id="login-box"):
            yield Static("💰 Expense Manager", id="title")
            yield Static("Sign in to your account", id="subtitle")
            
            # Email field
            with Vertical(classes="field"):
                yield Label("Email")
                yield Input(placeholder="Enter your email", id="email")
            
            # Password field
            with Vertical(classes="field"):
                yield Label("Password")
                yield Input(placeholder="Enter your password", password=True, id="password")
            
            # Login button
            yield Button("Login", variant="primary", id="login-btn")
            
            # Footer
            with Horizontal(id="footer"):
                yield Static("New user? ")
                yield Static("Sign Up", id="signup-link")
    
    async def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle login button click"""
        if event.button.id == "login-btn":
            email = self.query_one("#email", Input).value
            password = self.query_one("#password", Input).value

        self.log("Button pressed!")

        # Validate inputs
        if not email or not password:
            self.notify("Please fill in all fields", severity="error")
            return

        # Show loading state
        button = self.query_one("#login-btn", Button)
        button.disabled = True
        button.label = "Logging in..."
        
        try:
            auth = Auth()
            # Make API call
            result = await auth.login(email, password)
            
            if result["success"]:
                self.notify("Login successful!", severity="information")
                # TODO: Navigate to dashboard
                # self.app.push_screen("dashboard")
            else:
                self.notify(result["error"], severity="error")
                
        except Exception as e:
            self.notify(f"Connection error: {str(e)}", severity="error")
        
        finally:
            # Reset button
            button.disabled = False
            button.label = "Login"
        
        # TODO: Add your login logic here
        self.notify(f"Logging in with: {email}")