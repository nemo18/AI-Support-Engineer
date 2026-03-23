import json
from dataclasses import dataclass
from pathlib import Path

from app.config import settings


@dataclass(slots=True)
class Runbook:
    id: str
    title: str
    systems: list[str]
    keywords: list[str]
    severity: str
    escalation_target: str
    summary_template: str
    actions: list[str]


class KnowledgeBase:
    def __init__(self, path: str | None = None) -> None:
        configured_path = path or settings.knowledge_base_path
        self.path = Path(configured_path)
        payload = json.loads(self.path.read_text())
        self.runbooks = [Runbook(**item) for item in payload["runbooks"]]

    def search(self, message: str, product_area: str | None = None) -> tuple[Runbook | None, float]:
        normalized = f"{message} {product_area or ''}".lower()
        best_runbook = None
        best_score = 0.0

        for runbook in self.runbooks:
            hits = sum(1 for keyword in runbook.keywords if keyword in normalized)
            score = hits / max(len(runbook.keywords), 1)
            if score > best_score:
                best_runbook = runbook
                best_score = score

        return best_runbook, round(best_score, 2)
