from finforensic_report_generator.report import analyze

def test_html_contains_summary():
    out = analyze([{"summary": "3 anomalies"}])
    assert "3 anomalies" in out["html"]
    assert out["html"].startswith("<!doctype html>")

def test_empty_report():
    assert "No results" in analyze([])["html"]
