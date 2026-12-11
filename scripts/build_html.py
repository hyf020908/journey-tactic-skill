"""Print a standalone HTML guide to a sibling PDF with a Chromium browser."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def find_browser():
    for name in ("chromium", "chromium-browser", "google-chrome", "msedge", "chrome"):
        executable = shutil.which(name)
        if executable:
            return executable
    for app in ("Google Chrome", "Microsoft Edge", "Chromium"):
        path = Path("/Applications") / f"{app}.app" / "Contents/MacOS" / app
        if path.is_file():
            return str(path)
    for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if root := os.environ.get(variable):
            for relative in ("Google/Chrome/Application/chrome.exe",
                             "Microsoft/Edge/Application/msedge.exe"):
                path = Path(root) / relative
                if path.is_file():
                    return str(path)
    raise SystemExit("需要 Chrome、Edge 或 Chromium。也可直接打开 HTML 并打印为 PDF。")


def build(source: Path):
    source = source.resolve(strict=True)
    if source.suffix.lower() != ".html":
        raise SystemExit("Expected an .html source")
    browser = find_browser()
    with tempfile.TemporaryDirectory(dir=source.parent) as temp:
        pdf = Path(temp) / "guide.pdf"
        subprocess.run([
            browser, "--headless", "--no-first-run", "--disable-extensions",
            f"--user-data-dir={Path(temp) / 'profile'}", "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}", source.as_uri(),
        ], check=True, timeout=120)
        if not pdf.is_file() or not pdf.stat().st_size:
            raise SystemExit("浏览器未生成 PDF。")
        pdf.replace(source.with_suffix(".pdf"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    build(parser.parse_args().source)
