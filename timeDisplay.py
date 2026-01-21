import time
from textual.app import RenderResult
from textual.widget import Widget


class TimeDisplay(Widget):

	def __init__(self, unit: str) -> None:
		super().__init__()
		self.unit = unit

	def on_mount(self) -> None:
		self.watch(self.app, "current_time", self.refresh)

	@property
	def appTime(self):
		return self.app.current_time

	def render(self) -> RenderResult:
		match self.unit:
			case "s":
				return self.render_sec()
			case "m":
				return self.render_min()
			case "h":
				return self.render_hour()
			case "f":
				return self.render_full()
			case "d":
				return self.render_date()
			case _:
				raise ValueError("how did this happen")

	def render_min(self) -> RenderResult:
		return f"{self.appTime.tm_min:02}"
	
	def render_hour(self) -> RenderResult:
		return f"{self.appTime.tm_hour:02}"
	
	def render_sec(self) -> RenderResult:
		return f"{self.appTime.tm_sec:02}"
	
	def render_full(self) -> RenderResult:
		return (
			f"{self.appTime.tm_hour:02}:"
			f"{self.appTime.tm_min:02}:"
			f"{self.appTime.tm_sec:02}"
		)

	def render_date(self) -> RenderResult:
		return time.strftime("%A, %B, %d", self.appTime)

# ● filled circle
# ○ Empty circle
# ◒ - Circle with upper half black (U+25D2)
# ◓ - Circle with lower half black (U+25D3)
