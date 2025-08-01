import typer
from get_papers_list.utils import search_and_filter_papers
from get_papers_list.exportCsv import save_to_csv

app = typer.Typer()

@app.command()
def search_query(query: str, file: str = "results.csv", debug: bool = False):
    papers = search_and_filter_papers(query, debug=debug)
    save_to_csv(papers, file)
    typer.echo(f"Saved {len(papers)} papers to {file}")

if __name__ == "__main__":
    app()
