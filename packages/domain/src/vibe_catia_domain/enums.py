"""Domain enums mirroring canonical contract semantics."""

from __future__ import annotations

from enum import Enum


class RiskClass(str, Enum):
    """Risk profile for operation and mutation execution."""

    READ_ONLY = "read_only"
    SAFE_WRITE = "safe_write"
    GUARDED_WRITE = "guarded_write"
    UNSUPPORTED = "unsupported"


class JobState(str, Enum):
    """Canonical job lifecycle states."""

    QUEUED = "queued"
    RUNNING = "running"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    COMPLETED_WITH_WARNINGS = "completed_with_warnings"
    FAILED = "failed"
    CANCELLED = "cancelled"
    ROLLED_BACK = "rolled_back"


class ArtifactClass(str, Enum):
    """Canonical artifact classes for registry and evidence."""

    STRUCTURED_RESULT = "structured_result"
    REPORT = "report"
    EXPORT = "export"
    BACKUP = "backup"
    TRACE_BUNDLE = "trace_bundle"
    REPLAY_FIXTURE = "replay_fixture"
    SCREENSHOT = "screenshot"
    LOG_BUNDLE = "log_bundle"
    CAPABILITY_SNAPSHOT = "capability_snapshot"


class ApprovalDecisionType(str, Enum):
    """Supported outcomes for approval decisions."""

    APPROVE = "approve"
    REJECT = "reject"
    REQUEST_MODIFICATION = "request_modification"
