"""Launch native BPL with a private curl configuration, or register its Jupyter kernel."""
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
from shutil import which
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    bpl = which("bpl")
    if not bpl:
        sys.exit("Install basedpl and put bpl on PATH")
    with TemporaryDirectory(prefix="bllm-") as home:
        if sys.argv[1:] == ["--install"]:
            spec = dict(argv=[sys.executable, "-m", "bllm", "--kernel", "-f", "{connection_file}"],
                        display_name="BPL (bllm)", language="bpl", interrupt_mode="message")
            Path(home, "kernel.json").write_text(json.dumps(spec))
            return subprocess.call(["jupyter", "kernelspec", "install", "--user", "--name", "bllm", home])
        env = dict(os.environ, CURL_HOME=home, BLLM_CURL_HOME=home,
                   BLLM_PATH=str(Path(__file__).with_name("bllm.bpl").resolve()))
        try:
            version("python-fastllm")
        except PackageNotFoundError:
            pass
        else:
            from ._catalog import export_catalog
            env["BLLM_CATALOG"] = str(Path(home, "catalog.json"))
            export_catalog(env["BLLM_CATALOG"])
        return subprocess.call([bpl, *sys.argv[1:]], env=env)


if __name__ == "__main__":
    sys.exit(main())
