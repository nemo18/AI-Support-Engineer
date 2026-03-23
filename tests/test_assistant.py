from app.models import ChatRequest
from app.services.assistant import SupportEngineerAssistant


def test_matches_authentication_runbook() -> None:
    assistant = SupportEngineerAssistant()
    response = assistant.respond(
        ChatRequest(
            message="Customers cannot login after OAuth change and every token refresh returns 401.",
            customer_tier="enterprise",
            product_area="identity",
        )
    )

    assert response.matched_runbook == "auth-login-failures"
    assert response.escalation_recommended is True
    assert "identity-service" in response.suspected_systems


def test_falls_back_to_generic_triage_for_unknown_issue() -> None:
    assistant = SupportEngineerAssistant()
    response = assistant.respond(
        ChatRequest(message="A customer has a vague report with no reproducible technical symptom yet.")
    )

    assert response.matched_runbook is None
    assert response.action_plan.title == "Baseline incident triage"
