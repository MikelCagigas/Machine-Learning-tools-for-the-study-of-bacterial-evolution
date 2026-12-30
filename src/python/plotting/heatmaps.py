"""Draw the thesis heatmaps without changing the order or labels of the samples."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.colors import BoundaryNorm, ListedColormap


# These are file labels in the original plotting order, including m7 and m8.
PANELS = (
    ("Ara-1", "m1"),
    ("Ara-2", "m2"),
    ("Ara-3", "m3"),
    ("Ara-4", "m4"),
    ("Ara-5", "m5"),
    ("Ara-6", "m6"),
    ("Ara-7", "m7"),
    ("Ara-8", "m8"),
    ("Ara+1", "p1"),
    ("Ara+2", "p2"),
    ("Ara+3", "p3"),
    ("Ara+4", "p4"),
    ("Ara+5", "p5"),
    ("Ara+6", "p6"),
)
FREQUENCY_COLOURS = ("#24679b", "#1ada2d", "#ff9e3d", "#f00408")
FREQUENCY_BOUNDS = (0.0, 0.25, 0.50, 0.75, 1.0)


def draw_heatmap(table: pd.DataFrame, label: str, *, grouped: bool) -> None:
    """Create one figure in the current Matplotlib session, without saving it."""
    values = table.set_index("Mutation")

    # The thesis numbers every fifth column using the width before indexing.
    # These are sample positions, independent of the generation labels.
    ticks = [i if i % 5 == 0 else "" for i in range(1, table.shape[1] + 1)]
    bounds = FREQUENCY_BOUNDS
    colours = FREQUENCY_COLOURS
    bar_options = {}

    if grouped:
        # Regional sums can exceed one. Each matrix has its own upper bound.
        upper = max(1.1, values.max().max() + 0.1)
        bounds = (*bounds, upper)
        colours = (*colours, "#790002")
        bar_options = {"shrink": 0.8, "aspect": 40, "pad": 0.04}

    palette = ListedColormap(colours)
    plt.figure(figsize=(10, 15))
    axes = plt.axes()
    sns.heatmap(
        values,
        mask=values == 0,
        cmap=palette,
        norm=BoundaryNorm(bounds, palette.N),
        yticklabels=False,
        xticklabels=ticks,
        cbar_kws=bar_options,
        ax=axes,
    )

    if grouped:
        # Keep the original Spanish title and the exact printed scale.
        bar = axes.collections[0].colorbar
        bar.set_ticks(bounds)
        bar.set_ticklabels(["0.00", "0.25", "0.50", "0.75", "1.00", ">1.00"])
        title = "Fijación de mutaciones a lo largo del tiempo " + label
    else:
        plt.xticks(rotation=45)
        title = label

    plt.title(title, fontsize=20, fontweight="bold", y=1.06)


def draw_population_heatmaps(data_dir: Path, *, grouped: bool) -> None:
    """Read each archived TSV and open its figure in the original sequence."""
    folder = data_dir / ("Categorized" if grouped else "AF")
    prefix = "Categorized_AF_matrix" if grouped else "AF_matrix"
    for label, suffix in PANELS:
        table = pd.read_csv(folder / f"{prefix}_{suffix}.tsv", sep="\t")
        draw_heatmap(table, label, grouped=grouped)
