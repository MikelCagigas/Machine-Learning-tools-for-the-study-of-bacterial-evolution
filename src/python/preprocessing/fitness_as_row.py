# Fitness by generation in both thesis representations.

import pandas as pd
import numpy as np
from pathlib import Path

# 1. Fitness observations
DATA_DIR = Path(__file__).resolve().parents[3] / "data"
raw = pd.read_csv(DATA_DIR / "Concatenated.LTEE.data.all.csv")
data_fit = raw[["Generation", "Population", "Fitness", "Complete"]]
data_fit["Population"] = data_fit["Population"].str.replace(" ", "")

# 2. Source filenames by population
# Each pair lists the grouped table first and the allele-frequency table second.
dic = {}
dic["Ara-1"] = ["Categorized_AF_matrix_m1.tsv", "AF_matrix_m1.tsv"]
dic["Ara-2"] = ["Categorized_AF_matrix_m2.tsv", "AF_matrix_m2.tsv"]
dic["Ara-3"] = ["Categorized_AF_matrix_m3.tsv", "AF_matrix_m3.tsv"]
dic["Ara-4"] = ["Categorized_AF_matrix_m4.tsv", "AF_matrix_m4.tsv"]
dic["Ara-5"] = ["Categorized_AF_matrix_m5.tsv", "AF_matrix_m5.tsv"]
dic["Ara-6"] = ["Categorized_AF_matrix_m6.tsv", "AF_matrix_m6.tsv"]
dic["Ara+1"] = ["Categorized_AF_matrix_p1.tsv", "AF_matrix_p1.tsv"]
dic["Ara+2"] = ["Categorized_AF_matrix_p2.tsv", "AF_matrix_p2.tsv"]
dic["Ara+3"] = ["Categorized_AF_matrix_p3.tsv", "AF_matrix_p3.tsv"]
dic["Ara+4"] = ["Categorized_AF_matrix_p4.tsv", "AF_matrix_p4.tsv"]
dic["Ara+5"] = ["Categorized_AF_matrix_p5.tsv", "AF_matrix_p5.tsv"]
dic["Ara+6"] = ["Categorized_AF_matrix_p6.tsv", "AF_matrix_p6.tsv"]

# 3. Fitness row for each population
for key, value in dic.items():
    AF_data = pd.read_csv(DATA_DIR / "AF" / value[1], sep="\t")
    Cat_data = pd.read_csv(DATA_DIR / "Categorized" / value[0], sep="\t")

    pop_fit_data = data_fit[data_fit["Population"] == key]

    # A single generation can have more than one observation.
    medias_por_generacion = pop_fit_data.groupby("Generation")["Fitness"].mean()

    # Both tables express generation numbers in thousands.
    medias_por_generacion.index = list(map(str, medias_por_generacion.index / 1000))
    medias_por_generacion.index = [
        'Gen' + generacion for generacion in medias_por_generacion.index
    ]

    cols_AF = AF_data.columns[1:]

    # Columns without an observation retain the missing value.
    generacion_fitness = dict.fromkeys(cols_AF, np.nan)

    for gene in medias_por_generacion.index:
        if gene in generacion_fitness.keys():
            generacion_fitness[gene] = medias_por_generacion[gene]

    AF_data.loc["Fitness"] = generacion_fitness
    Cat_data.loc["Fitness"] = generacion_fitness

    # The original progress message is part of the submitted output.
    print("Tocotocoto")
