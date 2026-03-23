const form = document.getElementById('assistant-form');
const responseNode = document.getElementById('response');

function renderResponse(payload) {
  responseNode.classList.remove('hidden');
  responseNode.innerHTML = `
    <div class="badges">
      <span class="badge severity-${payload.severity}">Severity: ${payload.severity}</span>
      <span class="badge">Confidence: ${Math.round(payload.confidence * 100)}%</span>
      ${payload.matched_runbook ? `<span class="badge">Runbook: ${payload.matched_runbook}</span>` : ''}
    </div>
    <h2>Recommended response</h2>
    <p>${payload.summary}</p>
    <p><strong>Suspected systems:</strong> ${payload.suspected_systems.join(', ')}</p>
    <h3>${payload.action_plan.title}</h3>
    <ul>${payload.action_plan.steps.map((step) => `<li>${step}</li>`).join('')}</ul>
    <p><strong>Escalation:</strong> ${payload.escalation_recommended ? `Yes — ${payload.escalation_target}` : 'Not immediately required'}</p>
  `;
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());

  const response = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    responseNode.classList.remove('hidden');
    responseNode.innerHTML = '<p>Unable to analyze the incident right now. Please try again.</p>';
    return;
  }

  renderResponse(await response.json());
});
