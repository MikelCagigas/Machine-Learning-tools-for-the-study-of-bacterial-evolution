# BART results by population

[View the notebook](../../notebooks/05_bart.ipynb)

These values come from the three saved console outputs in the thesis notebook. They retain the printed precision. No models were refitted.

## Model comparison

Each pair of columns shows the first row printed under that ranking criterion. Lower RMSE indicates a smaller prediction error. Higher mean R² indicates a better fit by that measure.

| Population | RMSE ranking · RMSE | RMSE ranking · mean R² | R² ranking · RMSE | R² ranking · mean R² |
| --- | ---: | ---: | ---: | ---: |
| Ara-1 | 0.0938 | 0.547 | 0.0938 | 0.547 |
| Ara-2 | 0.0856 | 0.623 | 0.0856 | 0.623 |
| Ara-4 | 0.133 | 0.403 | 0.133 | 0.403 |
| Ara-5 | 0.0811 | 0.667 | 0.0811 | 0.667 |
| Ara-6 | 0.0900 | 0.548 | 0.0900 | 0.548 |
| Ara+1 | 0.0849 | 0.147 | 0.0849 | 0.147 |
| Ara+2 | 0.131 | 0.344 | 0.136 | 0.356 |
| Ara+3 | 0.0913 | 0.680 | 0.0913 | 0.680 |
| Ara+4 | 0.116 | 0.285 | 0.120 | 0.447 |
| Ara+5 | 0.0849 | 0.499 | 0.0850 | 0.512 |

## Fixed tree count

The separate 20-tree comparison reports global RMSE and mean R². These figures come from the final saved output.

| Population | Global RMSE | Mean R² |
| --- | ---: | ---: |
| Ara-1 | 0.0946 | 0.73 |
| Ara-2 | 0.0778 | 0.75 |
| Ara-4 | 0.1295 | 0.57 |
| Ara-5 | 0.0867 | 0.68 |
| Ara-6 | 0.0954 | 0.35 |
| Ara+1 | 0.0916 | -0.03 |
| Ara+2 | 0.1243 | 0.45 |
| Ara+3 | 0.0972 | 0.64 |
| Ara+4 | 0.1194 | -0.16 |
| Ara+5 | 0.0861 | 0.54 |
