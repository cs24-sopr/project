#!/usr/bin/env python3
"""Unit tests for export_status_pdf.py."""

from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from scripts.export_status_pdf import collect_report_files, find_team_report


class TestExportStatusPdf(unittest.TestCase):
    """Test suite for weekly status report PDF bundler."""

    def test_find_team_report_matches_exact_sprint_file(self) -> None:
        """Verify exact sprint file selection without stale fallback."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            team_dir = Path(tmp_dir)
            (team_dir / "README.mdx").write_text("# Readme", encoding="utf-8")
            (team_dir / "sprint-4.mdx").write_text("# S4", encoding="utf-8")
            (team_dir / "sprint-5.mdx").write_text("# S5", encoding="utf-8")

            found_s4 = find_team_report(str(team_dir), 4)
            found_s5 = find_team_report(str(team_dir), 5)

            self.assertEqual(found_s4, str(team_dir / "sprint-4.mdx"))
            self.assertEqual(found_s5, str(team_dir / "sprint-5.mdx"))

    def test_find_team_report_returns_none_when_sprint_missing(self) -> None:
        """Verify missing sprint does not fall back to previous sprints."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            team_dir = Path(tmp_dir)
            (team_dir / "README.mdx").write_text("# Readme", encoding="utf-8")
            (team_dir / "sprint-4.mdx").write_text("# S4", encoding="utf-8")

            found_s5 = find_team_report(str(team_dir), 5)

            self.assertIsNone(found_s5)

    def test_find_team_report_matches_exact_kw_case_variants(self) -> None:
        """Verify KW matching for lowercase/uppercase names and extensions."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            team_dir = Path(tmp_dir)
            (team_dir / "KW47.mdx").write_text("# KW47", encoding="utf-8")
            (team_dir / "kw48.md").write_text("# KW48", encoding="utf-8")

            self.assertEqual(
                find_team_report(str(team_dir), 4),
                str(team_dir / "KW47.mdx"),
            )
            self.assertEqual(
                find_team_report(str(team_dir), 5),
                str(team_dir / "kw48.md"),
            )
            self.assertIsNone(find_team_report(str(team_dir), 6))

    def test_collect_report_files_skips_missing_team(self) -> None:
        """Verify teams without current-sprint reports are omitted."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            base = Path(tmp_dir)
            (base / "ri-wochenberichte").mkdir()
            (base / "ri-wochenberichte" / "kw48.mdx").write_text(
                "# RI", encoding="utf-8"
            )
            (base / "orga-lead-infra").mkdir()
            (base / "orga-lead-infra" / "sprint-5.mdx").write_text(
                "# Orga", encoding="utf-8"
            )
            (base / "coding-interactions").mkdir()
            (base / "coding-interactions" / "sprint-4.mdx").write_text(
                "# Coding S4", encoding="utf-8"
            )

            files = collect_report_files(str(base), sprint_num=5)
            team_ids = [team_id for team_id, _ in files]

            self.assertEqual(
                team_ids, ["ri-wochenberichte", "orga-lead-infra"]
            )


if __name__ == "__main__":
    unittest.main()
