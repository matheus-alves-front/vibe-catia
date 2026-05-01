"""Application-layer error types."""

from __future__ import annotations


class ApplicationError(RuntimeError):
    """Base application-layer error with stable machine code."""

    def __init__(self, message: str, *, code: str = "application_error") -> None:
        super().__init__(message)
        self.code = code


class UseCaseNotRegisteredError(ApplicationError):
    """Raised when required use case bindings are missing in container wiring."""

    def __init__(self, missing_use_cases: tuple[str, ...]) -> None:
        missing_list = ", ".join(missing_use_cases)
        super().__init__(
            f"Missing use case bindings: {missing_list}.",
            code="missing_use_case_bindings",
        )
        self.missing_use_cases = missing_use_cases
