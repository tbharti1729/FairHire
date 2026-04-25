const state = {
  apiBaseUrl: "",
  genderChart: null,
  tierChart: null,
  metrics: null,
};

const el = {
  apiBaseUrl: document.getElementById("apiBaseUrl"),
  datasetFile: document.getElementById("datasetFile"),
  analyzeBtn: document.getElementById("analyzeBtn"),
  uploadStatus: document.getElementById("uploadStatus"),
  dashboardSection: document.getElementById("dashboardSection"),
  simulationSection: document.getElementById("simulationSection"),
  suggestionsSection: document.getElementById("suggestionsSection"),
  suggestionsList: document.getElementById("suggestionsList"),
  genderChart: document.getElementById("genderChart"),
  tierChart: document.getElementById("tierChart"),
  biasAlert: document.getElementById("biasAlert"),
  simName: document.getElementById("simName"),
  simGender: document.getElementById("simGender"),
  simTier: document.getElementById("simTier"),
  simExperience: document.getElementById("simExperience"),
  simulateBtn: document.getElementById("simulateBtn"),
  simulationResults: document.getElementById("simulationResults"),
  simulationTableBody: document.getElementById("simulationTableBody"),
  simulationAlert: document.getElementById("simulationAlert"),
};

function setStatus(message, type = "muted") {
  el.uploadStatus.className = `status ${type}`;
  el.uploadStatus.textContent = message;
}

function api(path) {
  const base = state.apiBaseUrl.replace(/\/$/, "");
  return `${base}${path}`;
}

async function parseResponse(response) {
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(payload.detail || "Request failed");
  }
  return payload;
}

function renderCharts(metrics) {
  const genderLabels = ["Male", "Female"];
  const genderValues = genderLabels.map((label) => metrics.gender_bias[label] || 0);

  const tierLabels = ["Tier1", "Tier2", "Tier3"];
  const tierValues = tierLabels.map((label) => metrics.college_bias[label] || 0);

  if (state.genderChart) {
    state.genderChart.destroy();
  }
  if (state.tierChart) {
    state.tierChart.destroy();
  }

  state.genderChart = new Chart(el.genderChart, {
    type: "bar",
    data: {
      labels: genderLabels,
      datasets: [{
        label: "Selection Rate",
        data: genderValues,
        backgroundColor: ["#6366f1", "#f59e0b"],
        borderRadius: 8,
      }],
    },
    options: {
      responsive: true,
      scales: {
        y: {
          min: 0,
          max: 1,
          ticks: {
            callback: (value) => `${Math.round(value * 100)}%`,
          },
        },
      },
      plugins: {
        legend: { display: false },
      },
    },
  });

  state.tierChart = new Chart(el.tierChart, {
    type: "bar",
    data: {
      labels: ["Tier 1", "Tier 2", "Tier 3"],
      datasets: [{
        label: "Selection Rate",
        data: tierValues,
        backgroundColor: ["#22c55e", "#06b6d4", "#ef4444"],
        borderRadius: 8,
      }],
    },
    options: {
      responsive: true,
      scales: {
        y: {
          min: 0,
          max: 1,
          ticks: {
            callback: (value) => `${Math.round(value * 100)}%`,
          },
        },
      },
      plugins: {
        legend: { display: false },
      },
    },
  });
}

function renderBiasAlert(metrics) {
  const maleRate = Number(metrics.gender_bias.Male || 0);
  const femaleRate = Number(metrics.gender_bias.Female || 0);

  if (maleRate <= 0) {
    el.biasAlert.className = "alert warning";
    el.biasAlert.textContent = "Not enough male selection data to compute comparison.";
    return;
  }

  const lessPercent = Math.max(0, Math.round(((maleRate - femaleRate) / maleRate) * 100));

  if (femaleRate < maleRate) {
    el.biasAlert.className = "alert warning";
    el.biasAlert.textContent = `WARNING: Female candidates selected ${lessPercent}% less than male candidates`;
    return;
  }

  el.biasAlert.className = "alert success";
  el.biasAlert.textContent = "No lower selection rate detected for female candidates in this dataset.";
}

function renderSimulationResult(payload, input) {
  const originalLabel = payload.original_result === 1 ? "Selected" : "Rejected";
  const modifiedLabel = payload.modified_result === 1 ? "Selected" : "Rejected";
  const flippedGender = input.gender === "Male" ? "Female" : "Male";
  const anonymizedName = "Anonymous Candidate";

  el.simulationTableBody.innerHTML = `
    <tr>
      <td>Original Profile (${input.name}, ${input.gender})</td>
      <td>${originalLabel}</td>
    </tr>
    <tr>
      <td>Modified Profile (${anonymizedName}, ${flippedGender})</td>
      <td>${modifiedLabel}</td>
    </tr>
  `;

  if (payload.bias_detected) {
    el.simulationAlert.className = "alert danger";
    el.simulationAlert.textContent =
      "WARNING: Model decision changed due to sensitive attribute.";
  } else {
    el.simulationAlert.className = "alert success";
    el.simulationAlert.textContent =
      "Good sign: model decision remained stable after sensitive attribute change.";
  }

  el.simulationResults.classList.remove("hidden");
}

async function fetchMetricsAndSuggestions() {
  const metricsResponse = await fetch(api("/bias-metrics"));
  const metrics = await parseResponse(metricsResponse);

  const suggestionsResponse = await fetch(api("/fix-suggestions"));
  const suggestions = await parseResponse(suggestionsResponse);

  state.metrics = metrics;
  renderCharts(metrics);
  renderBiasAlert(metrics);

  el.suggestionsList.innerHTML = suggestions.map((item) => `<li>${item}</li>`).join("");

  el.dashboardSection.classList.remove("hidden");
  el.simulationSection.classList.remove("hidden");
  el.suggestionsSection.classList.remove("hidden");
}

el.analyzeBtn.addEventListener("click", async () => {
  try {
    state.apiBaseUrl = el.apiBaseUrl.value.trim() || state.apiBaseUrl;

    const file = el.datasetFile.files[0];
    if (!file) {
      setStatus("Please choose a CSV file first.", "alert warning");
      return;
    }

    if (!file.name.toLowerCase().endsWith(".csv")) {
      setStatus("Only CSV files are allowed.", "alert warning");
      return;
    }

    setStatus("Uploading and analyzing dataset...", "muted");

    const formData = new FormData();
    formData.append("file", file);

    const uploadResponse = await fetch(api("/upload"), {
      method: "POST",
      body: formData,
    });
    const uploadData = await parseResponse(uploadResponse);

    await fetchMetricsAndSuggestions();

    setStatus(
      `${uploadData.message}. Rows: ${uploadData.rows}, Columns: ${uploadData.columns}`,
      "alert success"
    );
  } catch (error) {
    setStatus(`Error: ${error.message}`, "alert danger");
  }
});

el.simulateBtn.addEventListener("click", async () => {
  try {
    state.apiBaseUrl = el.apiBaseUrl.value.trim() || state.apiBaseUrl;

    const payload = {
      name: el.simName.value.trim(),
      gender: el.simGender.value,
      college_tier: Number(el.simTier.value),
      experience: Number(el.simExperience.value),
    };

    if (!payload.name) {
      throw new Error("Name is required for simulation.");
    }
    if (Number.isNaN(payload.experience) || payload.experience < 0) {
      throw new Error("Experience must be a valid non-negative number.");
    }

    const simulationResponse = await fetch(api("/simulate"), {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const simulationData = await parseResponse(simulationResponse);
    renderSimulationResult(simulationData, payload);
  } catch (error) {
    el.simulationAlert.className = "alert danger";
    el.simulationAlert.textContent = `Error: ${error.message}`;
    el.simulationResults.classList.remove("hidden");
  }
});
