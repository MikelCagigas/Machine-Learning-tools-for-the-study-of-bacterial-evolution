# Notebook environments

[Project overview](../README.md) · [Python versions](../requirements.txt) · [R versions](../DESCRIPTION)

The author captured both Jupyter environments on 30 December 2026 under Linux on WSL2 (x86-64). The kernel labels are local names. They can differ on another machine.

| Notebook group | Runtime | Jupyter kernel |
| --- | --- | --- |
| 01–03 and 06 | CPython 3.11.14 | `ibbtec` · ipykernel 7.1.0 |
| 04 and 05 | R 4.5.2 | `bnML2` · IRkernel 1.3.2 |

The runtime versions agree with the metadata in all six notebooks. The package versions describe the environments on the capture date. The saved outputs predate that check, so the reports alone cannot establish every package version used to generate them.

## Which files use each package?

The table lists third-party packages imported directly by each part of the project. Python's standard library and packages bundled with R are omitted.

| Code | Direct imports |
| --- | --- |
| [Table preparation](../src/python/preprocessing) | numpy, pandas, pyranges |
| [Figure helpers](../src/python/plotting) | matplotlib, pandas, seaborn |
| [01 · Exploratory analysis](../notebooks/01_exploratory_analysis.ipynb) | matplotlib, pandas |
| [02 · AF](../notebooks/02_boruta_AF.ipynb) and [03 · Grouped features](../notebooks/03_boruta_categorical.ipynb) | Boruta, numpy, pandas, scikit-learn |
| [04 · Dynamic Bayesian networks](../notebooks/04_dynamic_bayesian_networks.ipynb) | bnlearn, dbnR, dplyr, magrittr, Rgraphviz, tidyr |
| [05 · BART](../notebooks/05_bart.ipynb) | dbarts, dplyr, ggplot2, purrr, sparseBART, tibble, tidyr |
| [06 · Mutation counts](../notebooks/06_mutation_counts.ipynb) | matplotlib, pandas, scipy |

Python imports the distributions `Boruta` and `scikit-learn` as `boruta` and `sklearn`. The R report records Bioconductor 3.22 (`BiocVersion` 3.22.0) alongside `Rgraphviz`.

## Coverage

The version files cover direct imports and Jupyter kernels. They omit unrelated packages, indirect dependencies, system libraries and package build details. They have not been tested as a complete environment restoration. See [archival limitations](methodology.md#archival-limitations) for the separate constraints on rerunning the analyses.
