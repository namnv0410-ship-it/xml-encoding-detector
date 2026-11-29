from pathlib import Path

from .validation_models import (
    ValidationReport,
)


class ValidationReportWriter:

    def write(
        self,
        report: ValidationReport,
        output_file: Path,
    ) -> Path:

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        lines: list[str] = []

        self._write_header(
            report,
            lines,
        )

        self._write_errors(
            report,
            lines,
        )

        self._write_warnings(
            report,
            lines,
        )

        self._write_footer(
            lines,
        )

        output_file.write_text(
            "\n".join(lines),
            encoding="utf-8",
        )

        return output_file

    def _write_header(
        self,
        report: ValidationReport,
        lines: list[str],
    ):

        lines.extend(
            [
                "=" * 50,
                "HONDA IMPORT REPORT",
                "=" * 50,
                "",
                f"Status   : {report.status}",
                f"Errors   : {report.error_count}",
                f"Warnings : {report.warning_count}",
                "",
            ]
        )

    def _write_errors(
        self,
        report: ValidationReport,
        lines: list[str],
    ):

        if not report.errors:
            return

        lines.append("ERRORS")
        lines.append("-" * 50)
        lines.append("")

        for issue in report.errors:

            lines.extend(
                [
                    f"[{issue.level}] {issue.code}",
                    "",
                    issue.message,
                    "",
                    "Gợi ý:",
                    issue.suggestion,
                    "",
                    "-" * 50,
                    "",
                ]
            )

    def _write_warnings(
        self,
        report: ValidationReport,
        lines: list[str],
    ):

        if not report.warnings:
            return

        lines.append("WARNINGS")
        lines.append("-" * 50)
        lines.append("")

        for issue in report.warnings:

            lines.extend(
                [
                    f"[{issue.level}] {issue.code}",
                    "",
                    issue.message,
                    "",
                    "Gợi ý:",
                    issue.suggestion,
                    "",
                    "-" * 50,
                    "",
                ]
            )

    def _write_footer(
        self,
        lines: list[str],
    ):

        lines.extend(
            [
                "=" * 50,
                "END OF REPORT",
                "=" * 50,
            ]
        )