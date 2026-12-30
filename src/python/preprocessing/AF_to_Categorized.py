# Category tables for the thesis.

import pandas as pd
import pyranges as pr
import numpy as np
import os
from pathlib import Path
import re

# 1. Reference table
DATA_DIR = Path(__file__).resolve().parents[3] / "data"
genes_pos = pr.read_bed(str(DATA_DIR / "GCF_000017985.1_ASM1798v1.bed"), as_df=True)

intergens = {}  # Intergenic intervals, keyed by their original position
n = len(genes_pos)

for i in range(n):
    if i == 0:  # Interval before the first entry
        num_gen = int(genes_pos.iloc[i]["Chromosome"].split("_")[-1])
        intergens[i] = [
            f"Intergenic_{num_gen}",
            np.int64(1),
            genes_pos.iloc[i]["Start"] - 1,
        ]
        continue

    if abs(genes_pos.loc[i - 1]["End"] - genes_pos.loc[i]["Start"]) == 1:
        continue  # No intervening interval

    num_gen = int(genes_pos.iloc[i]["Chromosome"].split("_")[-1])
    intergens[i] = [
        f"Intergenic_{num_gen}",
        genes_pos.iloc[i - 1]["End"] + 1,
        genes_pos.iloc[i]["Start"] - 1,
    ]

# Final interval after the last entry
num_gen = int(genes_pos.iloc[-1]["Chromosome"].split("_")[-1])
intergens[n] = [
    f"Intergenic_{num_gen+1}",
    genes_pos.iloc[-1]["End"] + 1,
    np.int64(4629999),
]

# Temporary table of intergenic intervals
temp = pd.DataFrame(
    list(intergens.values()),
    index=list(intergens.keys()),
    columns=["Chromosome", "Start", "End"],
)

genes_pos_full = pd.concat([genes_pos, temp], ignore_index=True)
genes_pos_full.sort_values(by="Start", inplace=True)  # Keep the original positional order
genes_pos_full.reset_index(drop=True, inplace=True)

# 2. Labels in the reference table
cats = []
for chrom in genes_pos_full["Chromosome"]:
    if re.match(r"Inter", chrom):
        pos = chrom.strip().split("_")[-1]
        cats.append(f"Inter_{pos}")
    else:
        pos = chrom.strip().split("_")[-1]
        cats.append(f"Cat_{pos}")
genes_pos_full["Categoria"] = cats

# 3. Display order for category labels


def clave_ordenacion_biologica(texto):
    texto = str(texto)

    # Sort by the numeric part of the label.
    match = re.search(r'(\d+)', texto)
    numero = int(match.group(1)) if match else 999999

    # At the same number, Inter precedes Cat.
    if "Inter" in texto:
        prioridad = 0
    else:
        prioridad = 1

    return (numero, prioridad)


# 4. Individual matrices
directory = os.fsencode(DATA_DIR / "AF")
for file in os.listdir(directory):
    file = str(file)
    nom = file.split("'")[1]
    raw_data = pd.read_csv(DATA_DIR / "AF" / nom, sep="\t")
    mutacion = raw_data["Mutation"]

    coords = []
    for word in mutacion:
        pos = word.split(":")[1]
        coords.append(pos)

    coords = [int(coords[i]) for i in range(0, len(coords))]

    cats_snps = []
    starts = genes_pos_full["Start"]
    ends = genes_pos_full["End"]

    n = len(starts)
    for pos in coords:
        fila = genes_pos_full[
            (genes_pos_full["Start"] <= pos) & (genes_pos_full["End"] >= pos)
        ]
        cat = fila["Categoria"].iloc[0]
        cats_snps.append(cat)

    raw_data["Mutation"] = cats_snps

    copia = raw_data.copy()
    copia = copia.groupby("Mutation").sum()

    indice_actual = copia.index.tolist()

    indice_ordenado_naturalmente = sorted(indice_actual, key=clave_ordenacion_biologica)

    copia = copia.reindex(indice_ordenado_naturalmente)
    # The submitted script leaves the final table in memory.
