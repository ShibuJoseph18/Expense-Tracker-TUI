from textual.app import ComposeResult
from textual.widgets import Input, Static, Label
from textual.containers import Container


class InputBox(Container):
    def __init__(self, placeholder: str = "Input", label: str = "", **kwargs):
        super().__init__(**kwargs)
        self.placeholder = placeholder
        self.label = label

    def compose(self) -> ComposeResult:
        if self.label:
            yield Label(self.label)
        yield Input(placeholder=self.placeholder)