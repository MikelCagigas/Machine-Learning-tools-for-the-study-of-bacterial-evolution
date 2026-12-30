# Local datasets

The thesis submission contained 90 data files. This directory contains only this guide. The [dataset catalogue](../docs/data_description.md) describes the files, their dimensions and the population labels used in the notebooks.

## Local layout

The code uses the following names relative to the repository root. The CSV and BED files originally sat beside the scripts. Both now belong under `data/`. Capitalisation and the original Spanish filenames are preserved.

```text
data/
├── README.md
├── Concatenated.LTEE.data.all.csv
├── GCF_000017985.1_ASM1798v1.bed
├── categorized_genoma.tsv
├── AF/
├── Categorized/
├── wfit/
└── Boruta/
    ├── AF/
    │   ├── Continuas/
    │   ├── Discretas/
    │   └── mutsAF_33.json
    └── Categorized/
        └── contador_categorias_33.json
```

The [Git ignore rules](../.gitignore) exclude all other contents of this folder and the default `outputs/` directory. The [archived results](../results) remain available for reading without local files. See [output location](../README.md#output-location) for the distinction between saved results and new exports.
