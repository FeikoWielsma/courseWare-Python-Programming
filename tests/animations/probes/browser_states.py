"""Read rendered click states from a built Slidev app, for the check_*.py probes."""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
BUN = shutil.which("bun") or "bun"


def enrichment_routes() -> dict[str, str]:
    """Map each native slide title in the student manifest to its route."""
    path = ROOT / ".courseware/fundamentals/student/manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    return {
        page["title"]: page["sourceId"]
        for page in manifest["pages"]
        if page["kind"] == "enrichment"
    }


def read_states(source: str, origin: str, plan: list[dict[str, Any]]) -> dict[str, Any]:
    """Run a browser script; it writes its results as JSON to the path in argv[4]."""
    template = Path(subprocess.run(
        [BUN, str(ROOT / "build/toolchain.ts"), "--path"],
        stdout=subprocess.PIPE, text=True, check=True,
    ).stdout.strip())
    browser = json.dumps((template / "build/browser.ts").as_posix())
    animation = json.dumps((Path(__file__).parent / "browser_support.ts").as_posix())
    with tempfile.TemporaryDirectory() as folder:
        script = Path(folder) / "read-states.ts"
        output = Path(folder) / "rendered.json"
        script.write_text(
            source % {"browser": browser, "animation": animation},
            encoding="utf-8", newline="\n",
        )
        result = subprocess.run(
            [BUN, str(script), origin, json.dumps(plan), str(output)],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        if result.returncode:
            raise RuntimeError(result.stderr[-4000:])
        return json.loads(output.read_text(encoding="utf-8"))
