from rich.console import Console
from rich.theme import Theme
from rich.rule import Rule
from rich.text import Text
AGENT_THEME = Theme(
    {
        # General
        "info": "cyan",
        "warning": "yellow",
        "error": "bold bright_red",
        "success": "bold green",
        "dim": "dim",
        "muted": "grey50",
        "border": "grey35",
        "highlight": "bold bright_cyan",

        # Roles
        "user": "bold bright_blue",
        "assistant": "bright_white",
        "system": "bold bright_magenta",

        # Agent
        "agent.name": "bold bright_cyan",
        "agent.start": "bold cyan",
        "agent.end": "bold green",
        "agent.thinking": "italic bright_magenta",
        "agent.status": "bold yellow",

        # Tools
        "tool": "bold bright_magenta",
        "tool.call": "bold magenta",
        "tool.result": "bright_cyan",
        "tool.read": "cyan",
        "tool.write": "bright_yellow",
        "tool.success": "bold green",
        "tool.error": "bold bright_red",

        # Streaming
        "token": "bright_white",
        "cursor": "bold bright_cyan",
        "streaming": "italic cyan",

        # Messages
        "message.user": "bright_blue",
        "message.assistant": "bright_white",
        "message.system": "bright_magenta",

        # Events
        "event.start": "bold cyan",
        "event.complete": "bold green",
        "event.error": "bold red",

        # Usage / Metrics
        "metric.label": "grey70",
        "metric.value": "bold bright_cyan",
        "metric.warning": "yellow",

        # UI
        "title": "bold bright_cyan",
        "subtitle": "grey70",
        "input": "bright_white",
        "placeholder": "grey50",
        "separator": "grey35",
        "footer": "dim grey70",
    }
)

_console:Console|None=None
def get_console()->Console:
    global _console
    if _console is None:
        _console = Console(theme=AGENT_THEME,highlight=False)
    return _console   


class TUI:
    def __init__(self,console:Console)->None:
        self.console = console or get_console()
        self._assistant_stream_open = False

    def begin_assistant  (self)->None:
        self.console.print() 
        self.console.print(Rule(Text("Assistant",style='assistant')))
        self._assistant_stream_open=True

    def end_assistant  (self)->None:
       if self._assistant_stream_open:
        self.console.print()
       self._assistant_stream_open=False   

      

    def stream_assistant_delta(self,content:str)->None:
        self.console.print(content,end="",markup=False)