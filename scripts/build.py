"""Compile a standalone Chinese guide beside its source using XeLaTeX."""

import argparse
from pathlib import Path
import subprocess
import tempfile


def build(source: Path) -> None:
    source = source.resolve(strict=True)
    if source.suffix != ".tex":
        raise ValueError("Expected a .tex source")
    with tempfile.TemporaryDirectory(dir=source.parent) as directory:
        command = [
            "xelatex", "-no-shell-escape", "-halt-on-error",
            "-interaction=nonstopmode", f"-output-directory={directory}", source.name,
        ]
        for _ in range(2):
            result = subprocess.run(command, cwd=source.parent, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT)
            if result.returncode:
                raise SystemExit(result.stdout.decode(errors="replace")[-4000:])
        log = (Path(directory) / source.with_suffix(".log").name).read_text(errors="replace")
        for line in log.splitlines():
            if "Missing character:" in line or "Overfull " in line:
                raise SystemExit(line)
        pdf = source.with_suffix(".pdf")
        (Path(directory) / pdf.name).replace(pdf)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    build(parser.parse_args().source)
