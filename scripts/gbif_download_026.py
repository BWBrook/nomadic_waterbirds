"""Request, poll and fetch DOI-stamped GBIF occurrence downloads.

Credentials come only from the environment (GBIF_USER, GBIF_PWD, GBIF_EMAIL);
they are never written to disk or printed. Raw downloads go to the ignored
``data/gbif/`` folder; the compact manifest under ``docs/`` records the
download key, DOI, predicate, record count and checksum so anyone can fetch
the identical snapshot from GBIF without credentials.

Usage:
    python3 scripts/gbif_download_026.py submit <name> <predicate.json>
    python3 scripts/gbif_download_026.py fetch <name>
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

API = "https://api.gbif.org/v1/occurrence/download"
ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "gbif_downloads_026_manifest.json"
DATA = ROOT / "data" / "gbif"


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}


def save_manifest(m: dict) -> None:
    MANIFEST.write_text(json.dumps(m, indent=2, sort_keys=True) + "\n")


def submit(name: str, predicate_path: str) -> None:
    user, pwd, email = (os.environ[k] for k in ("GBIF_USER", "GBIF_PWD", "GBIF_EMAIL"))
    predicate = json.loads(Path(predicate_path).read_text())
    body = {
        "creator": user,
        "notificationAddresses": [email],
        "sendNotification": False,
        "format": predicate.pop("format", "SIMPLE_CSV"),
        "predicate": predicate["predicate"],
    }
    req = urllib.request.Request(
        API + "/request",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Basic " + base64.b64encode(f"{user}:{pwd}".encode()).decode(),
        },
        method="POST",
    )
    key = urllib.request.urlopen(req, timeout=120).read().decode().strip()
    m = load_manifest()
    m[name] = {"key": key, "format": body["format"], "predicate": body["predicate"],
               "submitted": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    save_manifest(m)
    print(name, key)


def fetch(name: str) -> None:
    m = load_manifest()
    entry = m[name]
    meta = json.load(urllib.request.urlopen(f"{API}/{entry['key']}", timeout=60))
    entry.update({"status": meta["status"], "doi": meta.get("doi"),
                  "total_records": meta.get("totalRecords"),
                  "dataset_count": meta.get("numberDatasets"),
                  "gbif_size_bytes": meta.get("size")})
    if meta["status"] != "SUCCEEDED":
        save_manifest(m)
        print(name, meta["status"])
        return
    DATA.mkdir(parents=True, exist_ok=True)
    dest = DATA / f"{name}_{entry['key']}.zip"
    if not dest.exists():
        urllib.request.urlretrieve(meta["downloadLink"], dest)
    h = hashlib.sha256()
    with dest.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    entry.update({"sha256": h.hexdigest(), "local_path": str(dest.relative_to(ROOT)),
                  "citation": f"GBIF.org ({meta.get('created', '')[:10]}) GBIF Occurrence Download https://doi.org/{meta.get('doi')}"})
    save_manifest(m)
    print(name, "SUCCEEDED", entry["doi"], entry["total_records"])


if __name__ == "__main__":
    cmd, name = sys.argv[1], sys.argv[2]
    submit(name, sys.argv[3]) if cmd == "submit" else fetch(name)
