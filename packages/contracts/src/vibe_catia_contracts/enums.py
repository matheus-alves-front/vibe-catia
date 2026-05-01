"""Canonical enums used across Vibe CATIA transport contracts."""

from __future__ import annotations

from enum import Enum


class RiskClass(str, Enum):
    """Risk profile for tool/operation execution."""

    READ_ONLY = "read_only"
    SAFE_WRITE = "safe_write"
    GUARDED_WRITE = "guarded_write"
    UNSUPPORTED = "unsupported"


class ToolDomain(str, Enum):
    """Mandatory MCP tool domain groups."""

    ENVIRONMENT = "environment"
    SESSION = "session"
    DOCUMENT = "document"
    PRODUCT = "product"
    PART = "part"
    DRAWING = "drawing"
    MEASUREMENT = "measurement"
    EXPORT = "export"
    JOB = "job"
    REPORT = "report"
    MACRO = "macro"
    APPROVAL = "approval"
    ADMIN = "admin"


class JobState(str, Enum):
    """Canonical job state machine values."""

    QUEUED = "queued"
    RUNNING = "running"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    COMPLETED_WITH_WARNINGS = "completed_with_warnings"
    FAILED = "failed"
    CANCELLED = "cancelled"
    ROLLED_BACK = "rolled_back"


class ArtifactClass(str, Enum):
    """Canonical artifact registry classes."""

    STRUCTURED_RESULT = "structured_result"
    REPORT = "report"
    EXPORT = "export"
    BACKUP = "backup"
    TRACE_BUNDLE = "trace_bundle"
    REPLAY_FIXTURE = "replay_fixture"
    SCREENSHOT = "screenshot"
    LOG_BUNDLE = "log_bundle"
    CAPABILITY_SNAPSHOT = "capability_snapshot"


class ErrorDomain(str, Enum):
    """Domain partition for machine-readable errors."""

    MCP = "mcp"
    WORKER = "worker"
    APPLICATION = "application"
    DOMAIN = "domain"
    POLICY = "policy"
    CONTRACT = "contract"
    INFRASTRUCTURE = "infrastructure"


class SourceLayer(str, Enum):
    """Layer that emitted the error payload."""

    INTERFACE = "interface"
    APPLICATION = "application"
    DOMAIN = "domain"
    INFRASTRUCTURE = "infrastructure"
    WORKER = "worker"
    AGENT = "agent"
