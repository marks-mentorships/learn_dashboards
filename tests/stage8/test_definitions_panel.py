import pytest
import yaml

from verifier.checks import ROOT, metric, run_app

APP = "exercises/stage8/definitions_panel.py"
SHOWS_TEXT = ("markdown", "caption", "text", "header", "subheader", "info", "table", "dataframe")


@pytest.fixture
def page(tmp_path):
    data = yaml.safe_load((ROOT / "metrics" / "metrics.yml").read_text())
    for n, m in enumerate(data["metrics"]):
        m["description"] = f"Changed description number {n}."
        m["owner"] = f"Owner{n}"
    path = tmp_path / "metrics.yml"
    path.write_text(yaml.safe_dump(data))
    return run_app(APP, HOMESTAY_METRICS=str(path)), data["metrics"]


def test_tooltips(page):
    at, metrics = page
    for m in metrics:
        if metric(at, m["label"]).help != m["description"]:
            pytest.fail(f"Pass the description of {m['label']} from metrics.yml as help=.")


def test_definitions_expander(page):
    at, metrics = page
    panels = [e for e in at.expander if e.label == "Definitions"]
    if len(panels) != 1:
        pytest.fail('Add one st.expander("Definitions").')
    shown = [e.value for kind in SHOWS_TEXT for e in panels[0].get(kind)]
    text = " ".join(v.to_csv() if hasattr(v, "to_csv") else str(v) for v in shown)
    for m in metrics:
        for field in ("label", "description", "owner"):
            if m[field] not in text:
                pytest.fail(f"The expander must show the {field} of {m['label']}, read from metrics.yml.")
