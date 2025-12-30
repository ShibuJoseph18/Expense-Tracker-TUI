from textual.app import App, ComposeResult
from screens.user.login import Login
from textual.widgets import Header, Footer

class MyApp(App):
    CSS_PATH = "styles/login.tcss"
    BINDINGS = [("escape", "quit", "Quit the app")]
    TITLE = "Expense Tracker"
    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield Login()
        yield Footer()

    def action_quit(self):
        self.exit()


if __name__ == "__main__":
    app = MyApp()
    app.run()