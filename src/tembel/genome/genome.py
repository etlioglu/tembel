import os
import subprocess
from pathlib import Path

import requests
from tqdm import tqdm


def fetch_genome(species: str, release: int):
    print(f"Fetching genome release {release} for {species} from Ensembl...")
    genomes_dir = Path(os.environ["GENOMES_DIR"])

    if species == "human":
        species_short = "homo_sapiens"
        species_long = "Homo_sapiens.GRCh38"
        dest_dir = genomes_dir / "GRCh38_Ensembl" / f"release_{str(object=release)}"
    elif species == "mouse":
        species_short = "mus_musculus"
        species_long = "Mus_musculus.GRCm39"
    else:
        print("The script works for human or mouse.")

    print(dest_dir)
    if dest_dir.exists():
        print(f"{dest_dir} already exists, skipping download.")
        return

    base_url = f"https://ftp.ensembl.org/pub/release-{release}"

    # fasta and checksum urls
    fasta_url = f"{base_url}/fasta/{species_short}/dna/{species_long}.dna_sm.primary_assembly.fa.gz"
    fasta_sum_url = f"{base_url}/fasta/{species_short}/dna/CHECKSUMS"

    # gtf and checksum urls
    gtf_url = f"{base_url}/gtf/{species_short}/{species_long}.{release}.gtf.gz"
    gtf_sum_url = f"{base_url}/gtf/{species_short}/CHECKSUMS"

    # url check
    for url in [fasta_url, fasta_sum_url, gtf_url, gtf_sum_url]:
        resp = requests.head(url, allow_redirects=True)
        if resp.status_code != 200:
            print(f"Error fetching {url}")
            return

    dest_dir.mkdir(parents=False, exist_ok=False)

    downloads = {
        "fasta": (fasta_url, dest_dir / Path(fasta_url).name),
        "fasta_sum": (fasta_sum_url, dest_dir / f"fasta_{Path(fasta_sum_url).name}"),
        "gtf": (gtf_url, dest_dir / Path(gtf_url).name),
        "gtf_sum": (gtf_sum_url, dest_dir / f"gtf_{Path(gtf_sum_url).name}"),
    }

    for url, dest_file in downloads.values():
        resp = requests.get(url, stream=True)
        total = int(resp.headers.get("content-length", 0))
        with (
            open(dest_file, "wb") as f,
            tqdm(
                total=total,
                unit="B",
                unit_scale=True,
                desc=dest_file.name,
                colour="green",
            ) as bar,
        ):
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
                bar.update(len(chunk))

    for key, sum_key in [("fasta", "fasta_sum"), ("gtf", "gtf_sum")]:
        _, file = downloads[key]
        _, sum_file = downloads[sum_key]

        result = subprocess.run(
            ["grep", "-F", file.name, str(sum_file)],
            capture_output=True,
            text=True,
        )
        expected_sum, expected_blocks, *_ = result.stdout.split()

        result = subprocess.run(
            ["sum", str(file)], capture_output=True, text=True, check=True
        )
        actual_sum, actual_blocks = result.stdout.split()[:2]

        if actual_sum == expected_sum and actual_blocks == expected_blocks:
            print(f"Checksum OK: {file.name}")
        else:
            print(f"Checksum MISMATCH: {file.name}")

    
