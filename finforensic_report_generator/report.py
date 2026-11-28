"""Generate a portable HTML report from tool output."""

from __future__ import annotations

import html
import json

def analyze(rows, threshold=None):
    """Rows may be analysis results; returns a report object plus HTML."""
    title = "Forensic Analysis Report"
    items = []
    for row in rows:
        label = str(row.get("summary", row.get("title", "result")))
        items.append(f"<li>{html.escape(label)}</li>")
    body = "<ul>" + "".join(items) + "</ul>" if items else "<p>No results.</p>"
    document = (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<title>{html.escape(title)}</title>"
        "<style>body{font-family:system-ui;margin:2rem;max-width:900px}"
        "li{padding:.25rem 0}</style></head><body>"
        f"<h1>{html.escape(title)}</h1>{body}"
        "<footer>Generated offline by Financial Forensics Suite</footer></body></html>"
    )
    return {"summary": f"{len(items)} sections", "html": document}
