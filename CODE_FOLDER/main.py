
from rich.console import Console
from rich.table import Table

console = Console()
table = Table(title= "TABLE")
table.add_column("main1")
table.add_column("main2")
table.add_row("SHONE", "ARLENE")
table.add_row("HELLO", "WORLD")
console.print(table)