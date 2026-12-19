"""Calculs sur les notes."""


def moyenne(notes):
    """Moyenne des notes."""
    if not notes:
        raise ValueError("liste vide")
    total = 0
    for n in notes:
        total = total + n
    return total / len(notes)
