from textual.app import ComposeResult
from textual.containers import Container
from components.input import InputBox


class Login(Container):
    def compose(self) -> ComposeResult:
        yield InputBox(placeholder="Email", label="Email")
        yield InputBox(placeholder="Password", label="Password")