"""Draw the original heatmaps of allele frequencies."""

from pathlib import Path

if __package__:
    from .heatmaps import draw_population_heatmaps
else:
    from heatmaps import draw_population_heatmaps

BASE_DIR = Path(__file__).resolve().parents[3]

draw_population_heatmaps(BASE_DIR / "data", grouped=False)
