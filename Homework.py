import requests
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

console.print("\n[bold cyan]🌤 Weather Pro Dashboard[/bold cyan]\n", justify="center")

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data['current_condition'][0]

    table = Table(
        title=f"[bold magenta]Current Conditions in {city}[/bold magenta]",
        box=box.ROUNDED,
        expand=True
    )

    table.add_column("Parameter", style="cyan", justify="left")
    table.add_column("Value", style="yellow", justify="left")

    table.add_row("Condition", current['weatherDesc'][0]['value'])
    table.add_row("Temperature", f"{current['temp_C']}°C")
    table.add_row("Humidity", f"{current['humidity']}%")
    table.add_row("Wind Speed", f"{current['windspeedKmph']} km/h ({current['winddir16Point']})")
    table.add_row("Pressure", f"{current['pressure']} hPa")
    table.add_row("UV Index", current['uvIndex'])
    table.add_row("Visibility", f"{current['visibility']} km")

    console.print(Panel(table, border_style="bright_blue", expand=True))

else:
    console.print("[bold red]Something went wrong![/bold red]")