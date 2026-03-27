from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from loguru import logger
import time

class SentinelMonitor:
    def __init__(self):
        self.console = Console()
        self.start_time = time.time()

    def display_summary(self, status: str, metrics: dict):
        """Display a beautiful summary of the ETL run."""
        duration = time.time() - self.start_time
        
        table = Table(title="Sentinel ETL Execution Summary", show_header=True, header_style="bold magenta")
        table.add_column("Metric", style="dim", width=20)
        table.add_column("Value", justify="right")

        table.add_row("Status", f"[bold green]{status}[/bold green]" if status == "SUCCESS" else f"[bold red]{status}[/bold red]")
        table.add_row("Total Ingested", str(metrics.get("total_ingested", 0)))
        table.add_row("Valid Records", f"[green]{metrics.get('valid_count', 0)}[/green]")
        table.add_row("Invalid Records", f"[red]{metrics.get('invalid_count', 0)}[/red]")
        table.add_row("Loaded to Store", str(metrics.get("loaded_count", 0)))
        table.add_row("Duration", f"{duration:.2f}s")

        self.console.print("\n")
        self.console.print(Panel(table, expand=False, title="[bold blue]Sentinel ETL[/bold blue]", subtitle="v1.0.0"))
        self.console.print("\n")

    def log_step(self, step_name: str):
        self.console.print(f"[bold blue]>>>[/bold blue] Executing step: [cyan]{step_name}[/cyan]...")
