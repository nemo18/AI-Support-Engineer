# AI-Support-Engineer
# AI Support Engineer Assistant

A production-ready Python application that helps support and operations teams triage incidents using a curated runbook knowledge base, severity estimation, and escalation guidance.

## Features

- **Runbook-backed recommendations** for common support incidents such as authentication outages, API latency spikes, and billing webhook delays.
- **Structured JSON API** for integrating with internal dashboards or ticketing workflows.
- **Responsive web UI** for analysts to submit incidents and review recommended actions.
- **Production-friendly configuration** using environment variables.
- **Automated tests** covering core assistant behavior and HTTP endpoints.
- **Zero external runtime dependencies**, so it can run in constrained environments immediately.

## Quickstart

### Run the application

```bash
python -m app.server
```

Open `http://127.0.0.1:8000`.

## API

### `GET /health`
Returns basic readiness metadata.

### `POST /api/chat`
Example request body:

```json
{
  "message": "Enterprise customer login is failing with 401 token errors after deploy.",
  "customer_tier": "enterprise",
  "product_area": "identity"
}
```

The endpoint returns severity, confidence, suspected systems, escalation guidance, and an action plan.

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `AI_SUPPORT_APP_NAME` | `AI Support Engineer Assistant` | App title |
| `AI_SUPPORT_ENVIRONMENT` | `development` | Runtime environment label |
| `AI_SUPPORT_LOG_LEVEL` | `INFO` | Logging verbosity |
| `AI_SUPPORT_KNOWLEDGE_BASE_PATH` | `app/data/runbooks.json` | Runbook catalog path |

## Production deployment notes

- Run behind a reverse proxy such as Nginx, Caddy, or a platform ingress.
- Set `AI_SUPPORT_ENVIRONMENT=production` in deployed environments.
- Use process supervision (systemd, supervisord, container runtime) for restarts and health probes.
- Extend `app/data/runbooks.json` with organization-specific playbooks and escalation targets.
- If you later integrate an LLM provider, keep credentials in environment variables or a secret manager.

## Testing

```bash
pytest
```
