from src.honda_accounting.validation_models import (
    ValidationReport
)


report = ValidationReport()

print("Status =", report.status)

report.add_error(
    "E001",
    "Test Error",
    "Test Suggestion",
)

print("Status =", report.status)

print("Errors =", report.error_count)