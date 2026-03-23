from dataclasses import dataclass, asdict
from typing import Literal


Severity = Literal["low", "medium", "high", "critical"]
CustomerTier = Literal["standard", "business", "enterprise"]


@dataclass(slots=True)
class ChatRequest:
    message: str
    customer_tier: CustomerTier = "standard"
    product_area: str | None = None


@dataclass(slots=True)
class ActionPlan:
    title: str
    steps: list[str]


@dataclass(slots=True)
class ChatResponse:
    summary: str
    severity: Severity
    confidence: float
    suspected_systems: list[str]
    action_plan: ActionPlan
    escalation_recommended: bool
    escalation_target: str | None = None
    matched_runbook: str | None = None

    def to_dict(self) -> dict:
        payload = asdict(self)
        payload["confidence"] = round(float(payload["confidence"]), 2)
        return payload
