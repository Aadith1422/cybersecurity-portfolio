"""Offline validation of the supplied synthetic SOC dataset; standard library only."""
import csv
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict
from statistics import mean
import json

def analyze(path):
    groups = defaultdict(list)
    dispositions, severities = Counter(), Counter()
    ids = set()
    for row in csv.DictReader(path.open(newline="", encoding="utf-8")):
        if row["alert_id"] in ids:
            raise ValueError("Duplicate alert ID")
        ids.add(row["alert_id"])
        a, b, c = (datetime.fromisoformat(row[k]) for k in ("timestamp_created", "timestamp_detected", "timestamp_resolved"))
        if not a <= b <= c:
            raise ValueError("Invalid timestamp order")
        groups[row["category"]].append(((b-a).total_seconds()/60, (c-b).total_seconds()/60, row["disposition"]))
        dispositions[row["disposition"]] += 1
        severities[row["severity"]] += 1
    records = [v for group in groups.values() for v in group]
    def summarize(rows):
        return {"count": len(rows), "mttd_minutes": round(mean(r[0] for r in rows), 6), "mttr_minutes": round(mean(r[1] for r in rows), 6), "false_positive_pct": round(100 * sum(r[2]=="False Positive" for r in rows)/len(rows), 4)}
    return {"overall": summarize(records), "dispositions": dict(dispositions), "severity": dict(severities), "categories": {k:summarize(v) for k,v in sorted(groups.items())}}

if __name__ == "__main__":
    print(json.dumps(analyze(Path(__file__).resolve().parents[1]/"data/sample_soc_telemetry.csv"), indent=2))
