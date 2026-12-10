import json
from pathlib import Path
from datetime import date
from urllib.parse import urlparse

def validate(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty catalog")
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected a resource object")
        for key in ("name", "category", "description", "source", "license", "access", "limits"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"Missing or invalid {key}")
        name = row["name"].strip().casefold()
        if name in seen:
            raise ValueError(f"Duplicate resource: {name}")
        seen.add(name)
        url = urlparse(row["source"])
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError(f"Invalid source: {name}")
        if "reviewed" not in row:
            raise ValueError("Missing review status")
        if row["reviewed"] is not None:
            reviewed = date.fromisoformat(row["reviewed"])
            if reviewed > date.today():
                raise ValueError("Review date is in the future")
            evidence = row.get("license_source", "")
            if not isinstance(evidence, str) or not evidence.startswith(row["source"].rstrip("/") + "/blob/"):
                raise ValueError("Reviewed resource requires official license evidence")
    return len(rows)

if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "data" / "resources.json"
    print(f"Validated {validate(json.loads(path.read_text(encoding='utf-8')))} resources")
