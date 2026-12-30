"""Common axis styling for the figures in 01_exploratory_analysis.ipynb."""

from matplotlib.axes import Axes
from matplotlib.ticker import FuncFormatter


def generation_numbers(labels):
    """Convert the table's Gen50.0 notation to a generation number such as 50000."""
    return [float(str(label).replace("Gen", "")) * 1000 for label in labels]


def generation_formatter() -> FuncFormatter:
    """Give each axis its own formatter and display zero without a suffix."""
    return FuncFormatter(lambda value, _: f"{int(value / 1000)}k" if value != 0 else "0")


def style_spines(ax: Axes) -> None:
    """Use the same frame on each population panel."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#888888")
    ax.spines["bottom"].set_color("#888888")


def style_fitness_panel(ax: Axes, population: str, *, upper_limit: float) -> None:
    """Style one line panel, preserving the group's own y-axis range."""
    ax.set_title(population, fontsize=13, fontweight="bold", color="#333333")
    ax.xaxis.set_major_formatter(generation_formatter())
    ax.set_xlabel("Generaciones", fontsize=11)
    ax.set_ylim(0.95, upper_limit)
    if ax.get_subplotspec().is_first_col():
        ax.set_ylabel("Fitness relativo", fontsize=11)
    else:
        ax.set_ylabel("")
    ax.grid(axis="y", color="#E0E0E0", linestyle="--", linewidth=0.8)
    style_spines(ax)


def plot_fitness_line(ax: Axes, fitness, colour: str) -> None:
    """Draw a line segment with the markers used in both groups."""
    ax.plot(
        generation_numbers(fitness.index),
        fitness,
        color=colour,
        marker="o",
        markersize=5,
        linewidth=1.5,
    )
