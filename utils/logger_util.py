import logging

try:
    from rich.console import Console
    from rich.logging import RichHandler

    _logging_handlers = [
        RichHandler(console=Console(width=180), show_time=False, rich_tracebacks=True)
    ]
except ImportError:
    _logging_handlers = [logging.StreamHandler()]

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=_logging_handlers,
)

logger = logging.getLogger(__name__)
