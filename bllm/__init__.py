"""Unified synchronous LLM calls with shared message and tool formats in native BasedPL (BPL)."""

from pathlib import Path

__version__ = "0.1.0"
PATH = (Path(__file__).resolve().parent / "bllm.bpl").as_posix()


def load():
    "Load `bllm` into the `basedpl.bpl` workspace as `bllm` via `•load`."
    from basedpl import bpl
    return bpl(f'bllm ← •load "{PATH}"')


def load_ipython_extension(ipython=None):
    load()
