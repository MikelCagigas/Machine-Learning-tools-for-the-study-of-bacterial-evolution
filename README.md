# Machine Learning Tools for the Study of Bacterial Evolution

**Mikel Cagigas Riaño**  
Master’s thesis in Data Science · Universidad de Cantabria · 2026

[Abstract](#abstract) · [Notebooks and results](#notebooks-and-results) · [Methodology](docs/methodology.md) · [Datasets](docs/data_description.md) · [Repository layout](#repository-layout)

## Abstract

Which of the thousands of mutations that arise during evolution help a population adapt? A random mutation can improve, reduce or have no effect on fitness, an organism’s reproductive success. In a genome with thousands of genes, the number of possible evolutionary trajectories grows rapidly. Machine learning offers a way to study these complex patterns, but genomic datasets often contain too few observations to distinguish the contributions of so many variables.

This thesis investigates that question using data from Richard E. Lenski’s Long-Term Evolution Experiment (LTEE). Over more than 30 years, researchers have followed 12 independent populations of *Escherichia coli*. The analysis draws on measurements of allele frequencies and relative fitness spanning 60,000 generations.

We grouped mutations into genomic categories and used feature selection to reduce the number of variables. We then examined how the rate of mutation accumulation varied across populations and how it related to gains in fitness. Dynamic Bayesian networks helped us explore potential interactions between mutations, known as epistasis. Bayesian additive regression trees (BART) allowed us to assess the relative importance of individual predictors.

Mutation accumulation rates varied across populations. Among the thousands of mutations observed, the results suggest that a small subset made a substantial contribution to fitness gains. These findings point to candidates for experimental validation and illustrate how machine learning can help quantify evolutionary change.

## Notebooks and results

Start with the [population trajectories](notebooks/01_exploratory_analysis.ipynb) from Chapter 2. Each panel represents one population. Colour indicates time in the scatter plots, while the line plots show time on the horizontal axis.

All six notebooks include their saved outputs. You can read them on GitHub without installing software or downloading the datasets. The commentary is in English. Figures and console output retain the original Spanish wording from the thesis, *Herramientas de Machine Learning para el estudio de la evolución bacteriana*.

| Notebook | Language | What to look for |
| --- | --- | --- |
| [01 · Exploratory analysis](notebooks/01_exploratory_analysis.ipynb) | Python | Four figures tracing changes over time. |
| [02 · Boruta on allele frequencies](notebooks/02_boruta_AF.ipynb) | Python | [Feature counts by population](results/boruta/README.md#allele-frequencies). |
| [03 · Boruta on grouped features](notebooks/03_boruta_categorical.ipynb) | Python | [Counts for the grouped representation](results/boruta/README.md#grouped-features). |
| [04 · Dynamic Bayesian networks](notebooks/04_dynamic_bayesian_networks.ipynb) | R | [Paired diagrams for 11 populations](results/dbn/README.md). |
| [05 · Bayesian additive regression trees](notebooks/05_bart.ipynb) | R | [BART scores under two rankings](results/bart/README.md). |
| [06 · Mutation counts](notebooks/06_mutation_counts.ipynb) | Python | Count tables, a histogram, a density curve and percentiles. |

The [methodology guide](docs/methodology.md) explains how the analyses relate to each other. The [dataset catalogue](docs/data_description.md) describes the 90 data files in the thesis submission and explains why population coverage varies between analyses.

## Repository layout

| Location | Contents |
| --- | --- |
| [notebooks](notebooks) | Six analyses with explanations and saved outputs. |
| [results](results) | Tables and diagrams from the notebooks, formatted for browsing. |
| [src/python](src/python) | [Table preparation](src/python/preprocessing), [figure code](src/python/plotting) and [reporting helpers](src/python/reporting). |
| [src/R](src/R) | [Network functions](src/R/dbn), [regression functions](src/R/bart) and [shared export paths](src/R/paths.R). |
| [data](data/README.md) | Guide to the local file layout. The datasets are excluded. |
| [docs](docs) | Methodology, dataset descriptions and software environments. |
| [tests](tests) | Checks for broken links, Python syntax and figure integrity. |

## Software and reproducibility

| Notebooks | Saved kernel label | Runtime | Package versions |
| --- | --- | --- | --- |
| 01, 02, 03 and 06 | `ibbtec` | Python 3.11.14 | [requirements.txt](requirements.txt) |
| 04 and 05 | `bnML2` | R 4.5.2 | [DESCRIPTION](DESCRIPTION) |

The [environment notes](docs/environment.md) map the packages to the code that uses them. Both runtimes match the saved notebook metadata. Package versions come from the author’s kernel reports dated 30 December 2026.

The repository preserves the original results. Reproducing every analysis would require the datasets, the missing preprocessing exports and the function used in the final BART comparison. The [archival notes](docs/methodology.md#archival-limitations) describe these limitations.

From the repository root, run `python -m unittest discover -s tests -v` to check the archive. The tests use the Python standard library and read the saved notebooks without running the analyses.

## Output location

New exports go to `outputs/` by default. The [Python](src/python/reporting/paths.py) and [R](src/R/paths.R) helpers resolve relative paths from the repository root, whether the kernel starts there or in `notebooks/`.

<details>
<summary>Export settings and folder names</summary>

Set `LTEE_OUTPUT_DIR` before starting Jupyter to choose another destination. On macOS and Linux, for example, use the following command.

```sh
export LTEE_OUTPUT_DIR="$HOME/Thesis outputs"
```

For a single open kernel, set the variable before exporting.

| Kernel | Example |
| --- | --- |
| Python (after `import os`) | `os.environ["LTEE_OUTPUT_DIR"] = "~/Thesis outputs"` |
| R | `Sys.setenv(LTEE_OUTPUT_DIR = "~/Thesis outputs")` |

| Export | Folder relative to the chosen destination |
| --- | --- |
| BART comparison tables | `bart/RMSE/` and `bart/R2/` |
| DBN edge and summary tables | `dbn/edges/` and `dbn/summaries/` |
| DBN figures | `dbn/figures/` |
| Boruta tables and newly generated counts | `boruta_AF/` and `boruta_cat/` |
| Time-series JPEG | `figures/` |

An unset or empty variable uses the default destination. Folders are created on demand. Existing Boruta count files in `data/` take precedence over generated copies. Writing the same export twice can replace its previous version. Use a fresh destination to keep separate runs. Git ignores the default `outputs/` folder. Keep custom locations outside the checkout or add them to your local excludes.

</details>

## Copyright

Copyright © 2026 Mikel Cagigas Riaño. All rights reserved.

This repository is available for academic reference and portfolio review. Reuse, modification or redistribution of the author’s original code and analysis requires prior written permission, except as permitted by applicable law or GitHub’s terms. Third-party materials remain subject to their respective terms.
