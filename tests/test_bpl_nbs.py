"""Execute every pure-BPL notebook in `ship/` directly via `basedpl.notebook_runner`."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile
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
    # BasedPL runs every code cell, including live examples marked notest.
    nb = json.loads(nb_path.read_text())
    cells = [c for c in nb["cells"] if "notest" not in c["metadata"].get("nbdev", {})]
    if len(cells) == len(nb["cells"]):
        run_notebook(nb_path, save=False, compare=False)
        return
    # Keep relative •load paths anchored at the notebook directory.
    with NamedTemporaryFile(dir=nb_path.parent, mode="w", encoding="utf-8") as filtered:
        json.dump(dict(nb, cells=cells), filtered)
        filtered.flush()
        run_notebook(filtered.name, save=False, compare=False)
