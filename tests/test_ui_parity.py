"""Run: python3 tests/test_ui_parity.py (plain script, no pytest)."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(root), str(root.parent / "toolbox")]

import fill_slides
import finish_doc
from toolbox.panel import parity

ui = json.loads((root / "ui.json").read_text())

assert parity.check(ui) == [], parity.check(ui)

# Same input, same result: the page's argv parses to what the CLI gives for the same words.
a = finish_doc.build_parser().parse_args(["docs/x", "--pdfa"])
assert (a.path, a.pdfa) == ("docs/x", True)  # finish task: PATH [--pdfa]
a = fill_slides.build_parser().parse_args(["docs/s", "notes.txt"])
assert (a.folder, a.notes, a.build) == (Path("docs/s"), Path("notes.txt"), False)  # fill task
a = fill_slides.build_parser().parse_args(["docs/s", "--build"])
assert (a.folder, a.build) == (Path("docs/s"), True)  # build task: --build fixed
print("ok")
