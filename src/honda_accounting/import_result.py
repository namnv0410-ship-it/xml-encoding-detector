from dataclasses import dataclass
from pathlib import Path

from .validation_models import (
    ValidationReport,
)


@dataclass(slots=True)
class ImportResult:

    report: ValidationReport

    nk_xm_file: Path | None = None

    nk_mqc_file: Path | None = None

    @property
    def success(self) -> bool:
        return not self.report.has_errors