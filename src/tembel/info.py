import json

import typer
from rich.console import Console

app = typer.Typer()

console = Console()

okabe_ito = [
    "#E69F00",
    "#56B4E9",
    "#009E73",
    "#F0E442",
    "#0072B2",
    "#D55E00",
    "#CC79A7",
    "#000000",
]


@app.command(name="color-palette-show")
def color_palette_show():
    print("Okabe-Ito color palette:")
    for hex_code in okabe_ito:
        console.print(f"[{hex_code}]■■■■[/{hex_code}] {hex_code}")


@app.command(name="color-palette-python")
def color_palette_python():
    print("Okabe-Ito color palette:")
    print(json.dumps(okabe_ito))


@app.command(name="color-palette-r")
def color_palette_r():
    print("Okabe-Ito color palette:")
    print(
        'okabe_ito <- c("#E69F00", "#56B4E9", "#009E73", "#F0E442","#0072B2", "#D55E00", "#CC79A7", "#000000")'
    )
