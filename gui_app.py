"""Desktop GUI launcher for Forensic Report Generator."""

from finforensic_core.gui import launch
from finforensic_report_generator.report import analyze

if __name__ == "__main__":
    launch("Forensic Report Generator", analyze, db_path="finforensic-report-generator-cases.db")
