from app.models import ActionPlan, ChatRequest, ChatResponse
from app.services.knowledge_base import KnowledgeBase


class SupportEngineerAssistant:
    def __init__(self, knowledge_base: KnowledgeBase | None = None) -> None:
        self.knowledge_base = knowledge_base or KnowledgeBase()

    def respond(self, request: ChatRequest) -> ChatResponse:
        runbook, confidence = self.knowledge_base.search(request.message, request.product_area)

        if not runbook or confidence < 0.2:
            return ChatResponse(
                summary=(
                    "I could not confidently map this incident to a known runbook yet. "
                    "Start with triage: collect timestamps, affected tenant IDs, recent deploys, logs, "
                    "and blast radius before escalating."
                ),
                severity="medium",
                confidence=max(confidence, 0.15),
                suspected_systems=[request.product_area or "unknown"],
                action_plan=ActionPlan(
                    title="Baseline incident triage",
                    steps=[
                        "Confirm customer impact, start time, and affected environments.",
                        "Check dashboards, logs, and recent deployments for correlated anomalies.",
                        "Capture mitigation attempts and route the incident to the owning service team if impact grows.",
                    ],
                ),
                escalation_recommended=request.customer_tier in {"business", "enterprise"},
                escalation_target="Primary on-call" if request.customer_tier != "standard" else None,
                matched_runbook=None,
            )

        escalation_required = runbook.severity in {"high", "critical"} or request.customer_tier == "enterprise"
        summary = runbook.summary_template.format(customer_tier=request.customer_tier)
        return ChatResponse(
            summary=summary,
            severity=runbook.severity,  # type: ignore[arg-type]
            confidence=confidence,
            suspected_systems=runbook.systems,
            action_plan=ActionPlan(title=runbook.title, steps=runbook.actions),
            escalation_recommended=escalation_required,
            escalation_target=runbook.escalation_target if escalation_required else None,
            matched_runbook=runbook.id,
        )
