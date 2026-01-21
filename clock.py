import time

from textual.app import App, ComposeResult
from textual.reactive import reactive
from textual.widgets import Footer, Header, Static, Placeholder
from textual.containers import Horizontal
from timeDisplay import TimeDisplay


class Clock(App):
	current_time = reactive(time.localtime())

	CSS_PATH = "styles.tcss"
	BINDINGS = []

	def compose(self) -> ComposeResult:
		yield Horizontal(
			Placeholder("Left", id="left"),
			Placeholder("Middle", id="middle"),
			Placeholder("Right", id="right"),
		)
		yield TimeDisplay("s")
		yield TimeDisplay("m")
		yield TimeDisplay("h")
		yield TimeDisplay("f")
		yield TimeDisplay("d")
		yield Placeholder("HH:MM:SS", classes="numeric")
		yield Placeholder("DD:MM:YY", classes="numeric")

	def on_mount(self) -> None:
		self.set_interval(1, self.update_time)

	def on_key(self, event) -> None:
		match event.key:
			case "q":
				exit()

	def update_time(self) -> None:
		self.current_time = time.localtime()

# yield Header()
# yield Footer()