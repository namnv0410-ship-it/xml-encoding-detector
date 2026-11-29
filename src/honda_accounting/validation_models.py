from dataclasses import dataclass
from dataclasses import field


class ValidationLevel:
    ERROR = "ERROR"
    WARNING = "WARNING"


@dataclass(slots=True)
class ValidationIssue:
    level: str
    code: str
    message: str
    suggestion: str


@dataclass(slots=True)
class ValidationReport:

    errors: list[ValidationIssue] = field(
        default_factory=list
    )

    warnings: list[ValidationIssue] = field(
        default_factory=list
    )

    @property
    def has_errors(self) -> bool:
        return len(self.errors) > 0

    @property
    def has_warnings(self) -> bool:
        return len(self.warnings) > 0

    @property
    def error_count(self) -> int:
        return len(self.errors)

    @property
    def warning_count(self) -> int:
        return len(self.warnings)

    @property
    def status(self) -> str:

        if self.has_errors:
            return "FAILED"

        if self.has_warnings:
            return "SUCCESS_WITH_WARNING"

        return "SUCCESS"

    def add_error(
        self,
        code: str,
        message: str,
        suggestion: str,
    ):
        self.errors.append(
            ValidationIssue(
                level=ValidationLevel.ERROR,
                code=code,
                message=message,
                suggestion=suggestion,
            )
        )

    def add_warning(
        self,
        code: str,
        message: str,
        suggestion: str,
    ):
        self.warnings.append(
            ValidationIssue(
                level=ValidationLevel.WARNING,
                code=code,
                message=message,
                suggestion=suggestion,
            )
        )