"""Tests for Log Analyzer"""

from predictiveops.analyzer import LogAnalyzer


def test_analyzer():
    analyzer = LogAnalyzer()
    result = analyzer.analyze(["log1", "log2"])
    assert result['total_logs'] == 2
