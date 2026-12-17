"""Unified synchronous LLM calls with shared message and tool formats in native BasedPL (BPL)."""

from pathlib import Path

__version__ = "0.1.0"
PATH = (Path(__file__).resolve().parent / "bllm.bpl").as_posix()


def register_magic(shell=None):
    "Register `%bpl` and `%%bpl` magics with IPython or `execnb.minipy`."
    if shell is None:
        import builtins
        get_ip = getattr(builtins, "get_ipython", None)
        if get_ip is not None: shell = get_ip()
    if shell is None: return
    try:
        from basedpl.notebooks import create_magic
        return create_magic(shell)
    except Exception:
        import sys
        ip_stub = sys.modules.pop("IPython", None)
        try: from basedpl import bpl
        finally:
            if ip_stub is not None: sys.modules["IPython"] = ip_stub
        def _bpl(line, cell=None):
            code = line if cell is None else cell.rstrip()
            show = not (cell is not None and code.endswith(";"))
            if not show: code = code[:-1]
            res = bpl._eval(code, {}, None, echo=cell is not None)
            if cell is None: return res.value
        shell.register_magic_function(_bpl, "line_cell", "bpl")


def load():
    "Load `bllm` into the `basedpl.bpl` workspace as `bllm` via `•load`."
    from basedpl import bpl
    return bpl(f'bllm ← •load "{PATH}"')


def load_ipython_extension(ipython=None):
    "Register `%%bpl` magics and load `bllm` into `basedpl.bpl`."
    if ipython is not None: register_magic(ipython)
    load()
