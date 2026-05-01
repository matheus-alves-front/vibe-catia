"""Canonical transport contracts for Vibe CATIA Platform."""

from .approval import ApprovalDecision, ApprovalDecisionType, ApprovalRequest
from .artifact import ArtifactRef
from .base import ContractModel, ContractValidationError, using_system_pydantic
from .capability import CapabilityAvailability, CapabilityProfile
from .enums import ArtifactClass, ErrorDomain, JobState, RiskClass, SourceLayer, ToolDomain
from .job import Job, JobItem, JobSummary
from .replay_fixture import ReplayFixture
from .report_payload import ReportFact, ReportInference, ReportPayload
from .schema import export_model_schema, export_schema_bundle
from .tooling import ToolError, ToolRequest, ToolResponse
from .versioning import (
    CONTRACT_VERSION,
    ContractVersionMetadata,
    attach_contract_version,
    is_backward_compatible_with_current,
    is_contract_version_supported,
    parse_semver,
)
from .worker import WorkerContext, WorkerOperationRequest, WorkerOperationResponse, WorkerWarning

__all__ = [
    "ApprovalDecision",
    "ApprovalDecisionType",
    "ApprovalRequest",
    "ArtifactClass",
    "ArtifactRef",
    "CONTRACT_VERSION",
    "CapabilityAvailability",
    "CapabilityProfile",
    "ContractModel",
    "ContractValidationError",
    "ContractVersionMetadata",
    "ErrorDomain",
    "JobState",
    "Job",
    "JobItem",
    "JobSummary",
    "ReplayFixture",
    "ReportFact",
    "ReportInference",
    "ReportPayload",
    "RiskClass",
    "SourceLayer",
    "ToolDomain",
    "ToolError",
    "ToolRequest",
    "ToolResponse",
    "WorkerContext",
    "WorkerOperationRequest",
    "WorkerOperationResponse",
    "WorkerWarning",
    "attach_contract_version",
    "export_model_schema",
    "export_schema_bundle",
    "is_backward_compatible_with_current",
    "is_contract_version_supported",
    "parse_semver",
    "using_system_pydantic",
]
