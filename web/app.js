const fields = {
  datasetCount: document.querySelector("#dataset-count"),
  criticalCount: document.querySelector("#critical-count"),
  highCount: document.querySelector("#high-count"),
  findingCount: document.querySelector("#finding-count"),
  findings: document.querySelector("#findings"),
  lineage: document.querySelector("#lineage"),
  refresh: document.querySelector("#refresh"),
};

async function loadReport() {
  fields.refresh.disabled = true;
  try {
    const response = await fetch("/api/report");
    const report = await response.json();
    renderReport(report);
  } finally {
    fields.refresh.disabled = false;
  }
}

function renderReport(report) {
  fields.datasetCount.textContent = report.dataset_count;
  fields.criticalCount.textContent = report.summary.critical;
  fields.highCount.textContent = report.summary.high;
  fields.findingCount.textContent = report.finding_count;

  fields.findings.innerHTML = report.findings
    .map((finding) => {
      const impact = finding.impact.length
        ? finding.impact.map((item) => `<li>${escapeHtml(item)}</li>`).join("")
        : "<li>No downstream assets found.</li>";
      return `
        <article class="finding ${escapeHtml(finding.severity)}">
          <div class="finding-header">
            <h3>${escapeHtml(finding.title)}</h3>
            <span class="badge">${escapeHtml(finding.severity)}</span>
          </div>
          <p class="dataset">${escapeHtml(finding.dataset)}</p>
          <p>${escapeHtml(finding.reason)}</p>
          <p><strong>Recommended action:</strong> ${escapeHtml(finding.recommendation)}</p>
          <ul class="impact">${impact}</ul>
        </article>
      `;
    })
    .join("");

  fields.lineage.innerHTML = report.lineage_edges
    .map(
      (edge) => `
        <div class="edge">
          <span>${escapeHtml(edge.from)}</span>
          <span class="arrow">to</span>
          <span>${escapeHtml(edge.to)}</span>
        </div>
      `,
    )
    .join("");
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

fields.refresh.addEventListener("click", loadReport);
loadReport();
