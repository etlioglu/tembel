import typer

from tembel import info

app = typer.Typer()


app.add_typer(
    typer_instance=info.app,
    name="info",
    help="Show info on various things like a color blind friendly color palette.",
)


if __name__ == "__main__":
    app()
