"""Lists your Hostino services with their next due date.

    HOSTINO_TOKEN=hst_pat_... python3 services.py

Needs Python 3.8+ (standard library only) and a token with the `services:read` scope.
"""
import json
import os
import sys
import urllib.error
import urllib.request

token = os.environ.get("HOSTINO_TOKEN")
if not token:
    sys.exit("Set HOSTINO_TOKEN (API / MCP → API tokens in the Hostino panel).")

req = urllib.request.Request("https://api.hostino.ai/v1/services", headers={"Authorization": f"Bearer {token}"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
except urllib.error.HTTPError as e:
    err = json.load(e)
    sys.exit(f"HTTP {e.code}: {err.get('error')} (request_id {err.get('request_id')})")

for s in data.get("services", []):
    print(f"{s.get('domain') or '-':32} {s.get('product', ''):24} {s.get('status', ''):10} due {s.get('next_due_date', '-')}")
