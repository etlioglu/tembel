import typer

from tembel import info
from tembel.genome import genome_app

app = typer.Typer()


app.add_typer(
    typer_instance=info.app,
    name="info",
    help="Show info on various things like a color blind friendly color palette.",
)

app.add_typer(
    typer_instance=genome_app.app,
    name="genome",
    help="List and fetch genomes and corresponding annotations from Ensembl.",
)


if __name__ == "__main__":
    app()
