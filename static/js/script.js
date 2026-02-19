async function scanUrl() {
    const urlInput = document.getElementById('urlInput').value;
    const resultDiv = document.getElementById('result');
    const loadingDiv = document.getElementById('loading');

    if (!urlInput) {
        alert("Please enter a URL");
        return;
    }

    loadingDiv.classList.remove('d-none');
    resultDiv.classList.add('d-none');
    resultDiv.innerHTML = '';

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: urlInput })
        });

        const data = await response.json();

        loadingDiv.classList.add('d-none');
        resultDiv.classList.remove('d-none');

        if (response.ok) {
            const isSafe = data.result === "Safe";
            const resultClass = isSafe ? "alert-success" : "alert-danger";
            const icon = isSafe ? "bi-check-circle-fill" : "bi-exclamation-triangle-fill";

            resultDiv.innerHTML = `
                <div class="alert ${resultClass} text-center shadow">
                    <h2 class="alert-heading"><i class="bi ${icon}"></i> ${data.result.toUpperCase()}</h2>
                    <p class="mb-0">Confidence Score: <strong>${data.confidence}%</strong></p>
                </div>
                
                <div class="card mt-4 border-secondary text-start">
                    <div class="card-header bg-dark text-white border-secondary">
                        <i class="bi bi-list-check"></i> Feature Analysis
                    </div>
                    <div class="card-body">
                        <ul class="list-group list-group-flush bg-dark">
                            ${generateFeatureList(data.features)}
                        </ul>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="alert alert-danger">Error: ${data.error}</div>`;
        }

    } catch (error) {
        loadingDiv.classList.add('d-none');
        resultDiv.classList.remove('d-none');
        resultDiv.innerHTML = `<div class="alert alert-danger">Failed to connect to server.</div>`;
    }
}

function generateFeatureList(features) {
    const featureNames = [
        "URL Length", "Shortening Service", "IP Address", "@ Symbol",
        "Double Slash Redirect", "Prefix/Suffix", "Sub Domains",
        "SSL State", "iFrame", "MouseOver", "RightClick"
    ];

    let html = '';
    features.forEach((val, index) => {
        const status = val === 1 ? '<span class="badge bg-danger">Suspicious</span>' : '<span class="badge bg-success">Safe</span>';
        if (index < featureNames.length) {
            html += `<li class="list-group-item bg-dark text-light border-secondary d-flex justify-content-between align-items-center">
                ${featureNames[index]}
                ${status}
            </li>`;
        }
    });
    return html;
}

// Dashboard Logic
document.addEventListener("DOMContentLoaded", function () {
    if (window.location.pathname === '/dashboard') {
        loadDashboardStats();
    }
});

async function loadDashboardStats() {
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();

        document.getElementById('totalScans').innerText = data.total;
        document.getElementById('phishingCount').innerText = data.phishing;
        document.getElementById('safeCount').innerText = data.safe;

        // Chart
        const ctx = document.getElementById('statsChart').getContext('2d');
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Safe', 'Phishing'],
                datasets: [{
                    data: [data.safe, data.phishing],
                    backgroundColor: ['#28a745', '#dc3545'],
                    borderColor: '#000',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom', labels: { color: 'white' } }
                }
            }
        });

        // Recent Scans Table
        const tableBody = document.getElementById('recentScansTable');
        data.recent.forEach(scan => {
            const row = `<tr>
                <td>${scan.id}</td>
                <td class="text-truncate" style="max-width: 200px;">${scan.url}</td>
                <td><span class="badge ${scan.prediction === 'Safe' ? 'bg-success' : 'bg-danger'}">${scan.prediction}</span></td>
                <td>${(scan.confidence * 100).toFixed(1)}%</td> 
                <td>${new Date(scan.timestamp).toLocaleString()}</td>
            </tr>`;
            tableBody.innerHTML += row;
        });

    } catch (error) {
        console.error("Error loading stats:", error);
    }
}
