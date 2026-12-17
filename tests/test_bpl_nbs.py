"""Execute every pure-BPL notebook in `ship/` directly via `basedpl.notebook_runner`."""

from pathlib import Path
import pytest
from basedpl.notebook_runner import run_notebook

SHIP_DIR = Path(__file__).resolve().parent.parent / "ship"
BPL_NBS = sorted(
    [p for p in SHIP_DIR.glob("*.ipynb") if p.name != "index.ipynb"]
    + ([SHIP_DIR / "index.ipynb"] if (SHIP_DIR / "index.ipynb").exists() else []),
    key=lambda p: (p.name == "index.ipynb", p.name),
)


@pytest.mark.parametrize("nb_path", BPL_NBS, ids=lambda p: p.name)
def test_bpl_notebook(nb_path):
    run_notebook(nb_path, save=False, compare=False)
