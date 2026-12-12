from pathlib import Path
from types import SimpleNamespace
from collections import Counter

import pytest
import yaml

from src.utils import DEFAULT_TRIAL_BANK, _resolve_feature, get_trial_spec, option_order


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("path", sorted((ROOT / "config").glob("config*.yaml")), ids=lambda p: p.stem)
def test_schedule(path):
    cfg = yaml.safe_load(path.read_text(encoding="utf8"))
    t = cfg["task"]
    labels = list(DEFAULT_TRIAL_BANK)
    if path.stem != "config":
        labels = labels[:3] + labels[3::4]
    assert t["conditions"] == labels
    assert t["total_trials"] == t["trial_per_block"] == len(labels)
    assert t["overall_seed"] == 49049
    assert cfg["timing"]["response_open_duration"] == 25
    assert cfg["timing"]["response_warning_duration"] == 5
    assert cfg["triggers"]["map"]["response_timeout"] == 45


def visual(feature):
    period = {"triangle": 120, "pentagon": 72, "square": 90}[feature["shape"]]
    return feature["shape"], feature["count"], feature["rotation"] % period, feature["layout"]


def test_unique_visible_options_and_items():
    cells, keys = {}, []
    for label in DEFAULT_TRIAL_BANK:
        spec = get_trial_spec(SimpleNamespace(), label)
        assert spec["practice"] == label.startswith("practice")
        assert set(spec["shape_cycle"]) == {"square", "triangle", "pentagon"}
        matrix = tuple(visual(_resolve_feature(spec, i//3, i%3)) for i in range(9))
        assert matrix[:8] not in cells, f"{label} duplicates {cells.get(matrix[:8])}"
        cells[matrix[:8]] = label
        options = list(map(visual, option_order(spec, 22784)))
        assert len(set(options)) == 4
        assert options.count(matrix[-1]) == 1
        keys.append(str(1 + options.index(matrix[-1])))
    assert len(cells) == 15
    assert "".join(keys) == "321421342311423"
    assert Counter(keys[3:]) == dict.fromkeys("1234", 3)


def test_reject_ambiguous_cycle():
    spec = get_trial_spec(SimpleNamespace(), "easy_01")
    spec["count_cycle"] = [1, 1, 3]
    with pytest.raises(ValueError):
        option_order(spec, 22784)
