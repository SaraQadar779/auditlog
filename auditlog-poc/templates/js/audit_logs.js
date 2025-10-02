async function fetchLogs() {
  const query = document.getElementById("searchQuery").value || "*";
  try {
    const res = await fetch(`/api/logs?q=${encodeURIComponent(query)}`);
    const data = await res.json();
    renderLogs(data.results || []);
  } catch (err) {
    console.error("Error fetching logs:", err);
  }
}

function renderLogs(logs) {
  const tbody = document.querySelector("#logsTable tbody");
  tbody.innerHTML = "";
  logs.forEach(log => {
    const row = document.createElement("tr");

    row.innerHTML = `
      <td>${log.timestamp || ""}</td>
      <td>${log.user_id || ""}</td>
      <td>${log.event_type || ""}</td>
      <td>${log.app_name || ""}</td>
      <td>${log.ip || ""}</td>
      <td>${renderAnomalyBadge(log.anomaly_score || 0)}</td>
    `;

    tbody.appendChild(row);
  });
}

function renderAnomalyBadge(score) {
  if (score >= 0.7) return `<span class="badge high">High</span>`;
  if (score >= 0.3) return `<span class="badge medium">Medium</span>`;
  return `<span class="badge low">Low</span>`;
}

async function summarizeLogs() {
  const query = document.getElementById("searchQuery").value || "*";
  try {
    const res = await fetch(`/api/logs/summary`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query })
    });
    const data = await res.json();
    document.getElementById("summaryText").textContent = data.summary || "No summary";
    document.getElementById("summarySection").classList.remove("hidden");
  } catch (err) {
    console.error("Error summarizing logs:", err);
  }
}
