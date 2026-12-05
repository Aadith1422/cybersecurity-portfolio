import os
import csv
import random
from datetime import datetime, timedelta
from opensearchpy import OpenSearch, helpers

HOST = os.environ["OPENSEARCH_HOST"]  # Hostname only; no scheme
PORT = 443
USER = os.environ["OPENSEARCH_USER"]
PASSWORD = os.environ["OPENSEARCH_PASSWORD"]

client = OpenSearch(
    hosts=[{"host": HOST, "port": PORT}],
    http_auth=(USER, PASSWORD),
    use_ssl=True,
    verify_certs=True,
    ssl_show_warn=False
)

INDEX_NAME = "soc-incidents"

# Explicit index mapping for accurate timestamp queries
index_body = {
    "mappings": {
        "properties": {
            "alert_id": {"type": "keyword"},
            "timestamp_created": {"type": "date", "format": "yyyy-MM-dd HH:mm:ss"},
            "timestamp_detected": {"type": "date", "format": "yyyy-MM-dd HH:mm:ss"},
            "timestamp_resolved": {"type": "date", "format": "yyyy-MM-dd HH:mm:ss"},
            "category": {"type": "keyword"},
            "disposition": {"type": "keyword"},
            "severity": {"type": "keyword"}
        }
    }
}

if not client.indices.exists(index=INDEX_NAME):
    client.indices.create(index=INDEX_NAME, body=index_body)
    print(f"Created index '{INDEX_NAME}'")

TOTAL_RECORDS = 1500
CATEGORIES = ["Brute Force", "Phishing", "Privilege Escalation", "Malware", "Lateral Movement", "IAM Credential Abuse", "Ransomware"]
SEVERITIES = ["Critical", "High", "Medium", "Low"]
BASE_TIME = datetime(2026, 8, 1, 0, 0, 0)

records = []
for i in range(1, TOTAL_RECORDS + 1):
    created_delta = timedelta(minutes=random.randint(0, 43200))
    ts_created = BASE_TIME + created_delta

    category = random.choices(CATEGORIES, weights=[25, 20, 15, 15, 10, 10, 5])[0]

    # Category behavioral injection
    if category == "Lateral Movement":
        detect_lag_sec = random.randint(900, 1500)   # 15 - 25 min latency
    elif category == "Brute Force":
        detect_lag_sec = random.randint(30, 180)
    else:
        detect_lag_sec = random.randint(60, 600)

    if category == "IAM Credential Abuse":
        disposition = random.choices(["False Positive", "True Positive", "Benign Positive"], weights=[65, 25, 10])[0]
    else:
        disposition = random.choices(["False Positive", "True Positive", "Benign Positive"], weights=[30, 55, 15])[0]

    if category == "Ransomware":
        resolve_lag_sec = random.randint(2400, 3600) # 40 - 60 min MTTR
        severity = "Critical"
    else:
        resolve_lag_sec = random.randint(300, 2100)
        severity = random.choices(SEVERITIES, weights=[15, 30, 40, 15])[0]

    ts_detected = ts_created + timedelta(seconds=detect_lag_sec)
    ts_resolved = ts_detected + timedelta(seconds=resolve_lag_sec)

    records.append({
        "alert_id": f"SOC-2026-{i:05d}",
        "timestamp_created": ts_created.strftime("%Y-%m-%d %H:%M:%S"),
        "timestamp_detected": ts_detected.strftime("%Y-%m-%d %H:%M:%S"),
        "timestamp_resolved": ts_resolved.strftime("%Y-%m-%d %H:%M:%S"),
        "category": category,
        "disposition": disposition,
        "severity": severity
    })

# Save CSV locally
with open("sample_soc_telemetry.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

# Bulk ingest into OpenSearch
actions = [{"_index": INDEX_NAME, "_source": row} for row in records]
success, failed = helpers.bulk(client, actions)
print(f"Ingestion complete: {success} documents indexed.")
