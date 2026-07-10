import os
from pathlib import Path

import typer

from tembel.genome import genome

app = typer.Typer()


@app.command(name="info", help='Explains how "tembel genome" works.')
def info():
    print(
        '"tembel genome" makes use of the environment variable "$GENOMES_DIR". It is probably better to use "genompy".'
    )


@app.command(name="list", help='List genomes stored within "$GENOMES_DIR".')
def list_genomes():
    genome_folder = Path(os.environ["GENOMES_DIR"])
    for entry in genome_folder.rglob(pattern="*"):
        print(entry)


@app.command(name="fetch", help="Fetch a genome from Ensembl.")
def fetch_genome(species: str, release: int):
    genome.fetch_genome(species=species, release=release)