# Reading the analyses

[Project overview](../README.md) · [Dataset catalogue](data_description.md)

The thesis compares changes in relative fitness with observations from the *E. coli* Long-Term Evolution Experiment. Two representations appear throughout the project. Allele frequency (AF) tables describe individual observations over time. Grouped tables summarise observations by genomic category. The two representations differ in what one row means, so their counts are in different units.

## Figures and feature counts

The [exploratory notebook](../notebooks/01_exploratory_analysis.ipynb) presents the population trajectories. It keeps panel layouts and axis limits in the cells. [Time-series styling](../src/python/plotting/time_series.py) and [heatmap formatting](../src/python/plotting/heatmaps.py) live in separate modules.

The two Boruta notebooks use the same section order. Inputs describe the tables, Analysis covers the original comparisons, Results shows the saved output and Tables describes the resulting representations. [Reporting functions](../src/python/reporting/boruta.py) contain the repeated Spanish messages. The [summary page](../results/boruta/README.md) preserves the printed counts for each representation.

**Reading the counts.** The first number in each saved summary comes from `temp.shape[0]`. It counts every row in the input table, including the final fitness row. The candidate count in the single-run log comes from `X.shape[1]`. Both notebooks set fitness aside as the response before building `X`. For example, the Ara-1 AF table has 26,090 rows and 26,089 predictors. The number after the arrow counts retained predictors only.

The [mutation counts notebook](../notebooks/06_mutation_counts.ipynb) gives a separate descriptive view of the distributions. Its placement at the end of the reading list does not imply a dependency on BART.

## Networks and regression

The [network gallery](../results/dbn/README.md) pairs two archived diagrams per population. The original notebook sometimes prints the next progress message before displaying a figure. The titles inside the diagrams identify the population and method. The R files separate [table layout](../src/R/dbn/input.R), [analysis](../src/R/dbn/analysis.R) and [figure code](../src/R/dbn/plot.R).

The [BART comparison](../results/bart/README.md) shows the first entry from each saved ranking and the separate fixed-tree comparison. Root mean squared error (RMSE) measures prediction error. Mean R² summarises fit. The same population can have different entries under the two criteria. The code separates [input formatting](../src/R/bart/input.R) from the [comparison function](../src/R/bart/analysis.R).

## Archival limitations

- The submitted [category](../src/python/preprocessing/AF_to_Categorized.py) and [fitness](../src/python/preprocessing/fitness_as_row.py) scripts leave tables in memory. They do not export all the files described in the catalogue.
- The final 20-tree comparison refers to `bart_pip_cat`. Its definition was absent from the submitted code. The original cell and its saved output are retained.

The repository checks cover file structure and saved content. The statistical analyses have not been rerun.
