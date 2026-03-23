from rich import print


# Info
print("[bold blue]Info:[/bold blue] The process has started.")

# Warning
print("[bold yellow]Warning:[/bold yellow] Something might go wrong!")

# Error
print("[bold red]Error:[/bold red] Something went really wrong!")


# Highlighting values or file paths

filename = "data.csv"
value = 42

print(f"Processing file: [bold green]{filename}[/bold green]")
print(f"Value returned: [bold magenta]{value}[/bold magenta]")


#3 Panels 

from rich.panel import Panel

print(Panel("[bold yellow]Warning: Disk space is low![/bold yellow]", title="⚠️ Warning"))
print(Panel(f"Processing file: [bold green]{filename}[/bold green]", title="File Info"))


# 4 Tables

from rich.table import Table

table = Table(title="Files to Process")
table.add_column("Filename", style="green", no_wrap=True)
table.add_column("Size (KB)", justify="right", style="cyan")
table.add_column("Status", style="yellow")

table.add_row("data1.csv", "120", "Pending")
table.add_row("report.xlsx", "450", "Done")
table.add_row("summary.txt", "30", "Error")

from rich.console import Console
console = Console()
console.print(table)


# Alter Fun
from rich import print
from rich.panel import Panel

def info(msg):
    print(f"[bold blue]Info:[/bold blue] {msg}")

def warn(msg):
    print(Panel(f"{msg}", title="⚠️ Warning", style="yellow"))

def error(msg):
    print(Panel(f"{msg}", title="❌ Error", style="red"))

info("Loading configuration...")
warn("Disk space low")
error("Failed to save file!")



# Hightlight inline 

def highlight_file(filename):
    return f"[bold green]{filename}[/bold green]"

def highlight_val(val):
    return f"[bold magenta]{val}[/bold magenta]"

print(f"Processing {highlight_file('data.csv')} with value {highlight_val(42)}")


# Progress

from rich.progress import track
import time

for i in track(range(10), description="Processing..."):
    time.sleep(0.3)  # simulate work


# Syntax

from rich.syntax import Syntax
from rich.console import Console

code = 'def hello(name):\n    return f"Hello {name}"'
syntax = Syntax(code, "python", theme="monokai", line_numbers=True)
console = Console()
console.print(syntax)