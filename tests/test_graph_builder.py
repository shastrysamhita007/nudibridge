import pytest
from src.core.graph_builder import order_concepts


def test_orders_basics_before_advanced():
    prereqs = {
        "scalar": [],
        "distance": ["scalar"],
        "speed": ["distance"],
    }
    result = order_concepts(["speed"], prereqs)
    assert result == ["scalar", "distance", "speed"]


def test_detects_cycle_instead_of_looping_forever():
    broken_prereqs = {
        "a": ["b"],
        "b": ["a"],
    }
    with pytest.raises(ValueError, match="Cycle detected"):
        order_concepts(["a"], broken_prereqs)