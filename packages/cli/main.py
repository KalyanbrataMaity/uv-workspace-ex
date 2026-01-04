import typer
from rich.console import Console
from core.news import fetch_headlines
from summarizer.summarize import summarize_text
import os
from dotenv import load_dotenv

app = typer.Typer()
console = Console()

load_dotenv()

@app.command()
def headlines(limit: int=5):
	headlines = fetch_headlines(limit)
	console.print(f"\n[bold blue]Top {limit} Hacker News Headlines:[/bold blue]")
	for i, title in enumerate(headlines, start=1):
		console.print(f"[green]{i}.[/green] {title}")

	api_key = os.getenv("OPENAI_API_KEY")
	if not api_key:
		console.print("[bold red]Error: OPENAI_API_KEY is not set[/bold red]")
		return
	
	summary = summarize_text(headlines, api_key)
	console.print(f"\n[bold green]Summary:[/bold green] {summary}")


if __name__ == "__main__":
	app()

	

