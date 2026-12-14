"""Recreate the standalone page and launcher icon from the template and pixel art."""
import base64
from pathlib import Path
import os
import runpy
import shutil
import tempfile

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent


def build():
    initial = Path.cwd()
    html = (TOOLS / "interface.html").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.chdir(tmp)
            assets = Path("work")
            assets.mkdir()
            runpy.run_path(str(TOOLS / "pixels.py"))
            for key in ("title", "cloud", "sky", "mobile"):
                data = (assets / f"{key}.png").read_bytes()
                url = "data:image/png;base64," + base64.b64encode(data).decode("ascii")
                html = html.replace(f"@{key}@", url)
            shutil.copyfile(assets / "icon.png", ROOT / "android" / "icon.png")
            (ROOT / "index.html").write_bytes(html.encode("utf-8"))
        finally:
            os.chdir(initial)


if __name__ == "__main__":
    build()
