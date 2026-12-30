"""Print the original Boruta notebook messages.

The Spanish text, spacing and separators match the archived output. Callers
supply the labels and counts. This module has no model or file dependencies.
"""


def population_header(population: str) -> None:
    """Start a population block in the progress log."""
    print("-" * 92)
    print(f"Procesamiento de datos para {population}")


def candidate_count(count: int) -> None:
    print(f"Numero de candidatos que le pasamos a Boruta en primera instancia: {count}")


def confirmed_count(count: int) -> None:
    print("Numero de candidatos confirmados:", count)


def count_with_tentative(count: int) -> None:
    print("Numero de mutaciones elegidas sumando las tentadoras", count)


def iteration_header(number: int) -> None:
    print("=" * 50)
    print(f"ITERACIÓN {number}")


def selected_count(count: int) -> None:
    print("Numero de mutaciones elegidas por Boruta", count)


def population_summary(population: str, original: int, retained: int) -> None:
    """Show the two counts in the original order, without recomputing them."""
    print(
        f"<<{population}>> Nº original de predictores: {original}"
        f" -> Reducción tras Boruta: {retained}"
    )
