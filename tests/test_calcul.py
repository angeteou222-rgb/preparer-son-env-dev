"""Tests de calcul.py."""

import pytest

from calcul import moyenne


def test_moyenne():
    """Moyenne simple."""
    assert moyenne([10, 12, 14]) == 12


def test_moyenne_liste_vide():
    """Liste vide : ValueError."""
    with pytest.raises(ValueError):
        moyenne([])
