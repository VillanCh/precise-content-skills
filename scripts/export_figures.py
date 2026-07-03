"""Batch-export figures from a manifest, producing PNG plus vector sources.

Markdown embeds PNG, but archives should keep an editable vector source (SVG or
PDF). This runner reads a JSON manifest describing each figure and regenerates
it in every requested format by invoking the corresponding plot script.

Manifest format (JSON list); paths are resolved relative to the manifest file:

    [
      {
        "script": "plot_benchmark.py",
        "output": "p95-latency.png",
        "formats": ["png", "svg"],
        "args": ["../../examples/benchmark/latency.csv",
                 "--kind", "bar", "--x", "mode", "--y", "latency_ms",
                 "--series", "model", "--error", "ci95",
                 "--ylabel", "P95 latency (ms)"]
      }
    ]

Usage
-----
    python export_figures.py                 # uses the default manifest
    python export_figures.py path/to/manifest.json
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
DEFAULT_MANIFEST = (
    SCRIPTS_DIR.parent / "examples" / "figures" / "figures.manifest.json"
)


def run_entry(entry: dict, manifest_dir: Path) -> list[Path]:
    script = SCRIPTS_DIR / entry["script"]
    if not script.exists():
        raise FileNotFoundError(f"script not found: {script}")

    output = Path(entry["output"])
    if not output.is_absolute():
        output = (manifest_dir / output).resolve()

    formats = entry.get("formats", ["png", "svg"])
    base_args = [str(a) for a in entry.get("args", [])]

    written = []
    for fmt in formats:
        out_path = output.with_suffix(f".{fmt}")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(script), *base_args, "--output", str(out_path)]
        subprocess.run(cmd, check=True, cwd=str(manifest_dir))
        written.append(out_path)
    return written


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "manifest", nargs="?", default=str(DEFAULT_MANIFEST),
        help=f"path to JSON manifest (default: {DEFAULT_MANIFEST})",
    )
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    if not manifest_path.exists():
        raise FileNotFoundError(f"manifest not found: {manifest_path}")

    entries = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest_dir = manifest_path.parent

    total = 0
    for entry in entries:
        written = run_entry(entry, manifest_dir)
        for path in written:
            print(f"wrote {path}")
            total += 1
    print(f"done: {total} file(s) from {len(entries)} figure(s)")


if __name__ == "__main__":
    main()
