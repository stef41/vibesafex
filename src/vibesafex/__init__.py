"""vibesafex - AI-generated code safety scanner for the vibe coding era."""

__version__ = "0.3.0"

from vibesafex.scanner import Scanner, ScanResult, Issue
from vibesafex.scanner import scan_file, scan_directory, scan_code
from vibesafex.fixer import fix_file, fix_source, FixResult, can_fix, FIXABLE_CODES
from vibesafex.complexity import (
    ComplexityAnalyzer, ComplexityConfig, ComplexityIssue, format_complexity_report,
)
from vibesafex.sarif import (
    SarifReport, SarifResult, from_scan_results, sarif_level,
)

__all__ = [
    "Scanner", "ScanResult", "Issue",
    "scan_file", "scan_directory", "scan_code",
    "fix_file", "fix_source", "FixResult", "can_fix", "FIXABLE_CODES",
    "ComplexityAnalyzer", "ComplexityConfig", "ComplexityIssue", "format_complexity_report",
    "SarifReport", "SarifResult", "from_scan_results", "sarif_level",
]
