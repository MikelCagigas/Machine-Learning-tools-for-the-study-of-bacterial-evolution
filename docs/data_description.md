# Dataset catalogue

[Project overview](../README.md) · [Local directory layout](../data/README.md) · [Methodology](methodology.md)

The submitted thesis folder contained **90 data files** across four formats. The catalogue describes that copy of the project. It excludes working drafts and files produced by subsequent runs. None of the 90 files are distributed here.

## Inventory

Paths are relative to `data/`. Each asterisk stands for a population or matrix label. Row counts exclude column headings and include the final fitness row wherever one is present.

| File or pattern | Files | Records per file | Contents |
| --- | ---: | ---: | --- |
| `Concatenated.LTEE.data.all.csv` | 1 | 928 | Competition observations for 12 populations, with 14 fields. |
| `GCF_000017985.1_ASM1798v1.bed` | 1 | 4,213 | Reference intervals, three fields without a header. |
| `categorized_genoma.tsv` | 1 | 8,394 | Derived reference table with `Categoria`, `Start` and `End`. |
| `AF/AF_matrix_*.tsv` | 14 | 1,749–26,089 | Allele frequency (AF) matrices. |
| `Categorized/Categorized_AF_matrix_*.tsv` | 14 | 1,310–5,315 | Grouped matrices with category identifiers. |
| `wfit/AF_Ara*_wfit.tsv` and `wfit/Cat_Ara*_wfit.tsv` | 24 | 1,311–26,090 | Twelve tables per representation with a fitness row. |
| `Boruta/AF/Continuas/*.tsv` | 11 | 7–32 | Retained AF rows with continuous values and a fitness row. |
| `Boruta/AF/Discretas/*.tsv` | 11 | 7–32 | Corresponding tables with discrete codes and a fitness row. |
| `Boruta/Categorized/*.tsv` | 11 | 6–40 | Retained grouped rows and a fitness row. |
| `Boruta/AF/mutsAF_33.json` | 1 | 11 population keys | Counts saved for the AF analysis. |
| `Boruta/Categorized/contador_categorias_33.json` | 1 | 11 population keys | Counts saved for the grouped analysis. |

The inventory totals 86 TSV files, two JSON files, one CSV and one BED file. The two JSON dictionaries are part of the original submission. Copies created in a local export folder are outside this inventory.

## How to read the tables

**Fitness observations.** The [fitness script](../src/python/preprocessing/fitness_as_row.py) reads the fields `Generation`, `Population`, `Fitness` and `Complete` from the competition table. Several observations can refer to the same population and generation.

**Matrix axes.** The first column is labelled `Mutation` in both representations. In the grouped tables it contains category identifiers. The other columns represent sampling times in thousands of generations. For example, `Gen0.5` denotes generation 500. The original matrix pairs contain 13–127 sampling columns. The Boruta tables contain 116–127. Column spacing can vary across the series.

**Fitness rows.** In the submitted `wfit` tables the last row has a blank identifier. Its values represent relative fitness. An empty observation at a generation indicates missing data and should be distinguished from a measured zero. The first number in each [Boruta summary](../results/boruta/README.md) counts all input rows, including fitness. The second counts retained features only.

## Why the totals vary

| Coverage | Meaning |
| --- | --- |
| 14 matrix labels | The two matrix directories each contain `m1`–`m8` and `p1`–`p6`. The submission does not establish what `m7` and `m8` represent. |
| 12 populations | The thesis maps `m1`–`m6` to Ara-1 through Ara-6 and `p1`–`p6` to Ara+1 through Ara+6. Each has two `wfit` tables. |
| 11 populations | Ara-3 has files in `wfit/`. The thesis describes a mismatch in sampling times that prevented its inclusion in the matched comparisons. The Boruta summaries and network gallery cover the remaining 11. |
| 10 populations | The [BART comparisons](../results/bart/README.md) cover ten populations. Each loop skips Ara+6 and continues with any remaining files. |

## Sources and version notes

- The thesis associates the competition data with Wiser, Ribeck and Lenski (2013), [Long-Term Dynamics of Adaptation in Asexual Populations](https://doi.org/10.1126/science.1243357), and cites a [Dryad record](https://doi.org/10.5061/dryad.0hc2m).
- Good et al. (2017), [The dynamics of molecular evolution over 60,000 generations](https://doi.org/10.1038/nature24287), provides context for the longitudinal observations. The exact source files and transformations behind every local matrix and the BED file have not been independently established.
- The submitted and working copies of `AF_matrix_m2.tsv` differ in an identifier on line 4. The numeric entries on that line agree. This catalogue uses the submitted copy.
- The references document the scientific context. Redistribution permissions for the local files have not been established.
