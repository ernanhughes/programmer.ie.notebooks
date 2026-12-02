"""Execute every notebook from a clean kernel in an empty temporary directory; record results."""
import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def main():
    report = {}
    for nb_path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        nb = nbformat.read(nb_path, as_version=4)
        with tempfile.TemporaryDirectory() as tmp:
            t0 = time.time()
            client = NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": tmp}})
            try:
                client.execute()
                status = "ok"
            except Exception as e:  # record, do not hide
                status = f"error: {type(e).__name__}: {str(e)[:300]}"
            report[nb_path.name] = {"status": status, "seconds": round(time.time() - t0, 1)}
        nbformat.write(nb, nb_path)  # store executed outputs
        print(nb_path.name, report[nb_path.name])
    (ROOT / "results" / "notebook_execution.json").write_text(json.dumps(report, indent=2))
    sys.exit(0 if all(v["status"] == "ok" for v in report.values()) else 1)


if __name__ == "__main__":
    main()
