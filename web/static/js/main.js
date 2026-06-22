// ===========================
// Global Variables
// ===========================
let editor;
let currentReport = '';

// ===========================
// Initialize CodeMirror Editor
// ===========================
document.addEventListener('DOMContentLoaded', function() {
    editor = CodeMirror.fromTextArea(document.getElementById('codeEditor'), {
        mode: 'text/x-csrc',
        theme: 'monokai',
        lineNumbers: true,
        autoCloseBrackets: true,
        matchBrackets: true,
        indentUnit: 4,
        tabSize: 4,
        lineWrapping: true
    });

    editor.setSize('100%', '500px');
    
    // Initialize event listeners
    initializeEventListeners();
    
    // Load theme preference
    loadThemePreference();
});

// ===========================
// Event Listeners
// ===========================
function initializeEventListeners() {
    // Analyze button
    document.getElementById('analyzeBtn').addEventListener('click', analyzeCode);
    
    // Clear button
    document.getElementById('clearBtn').addEventListener('click', clearEditor);
    
    // File upload
    document.getElementById('fileUpload').addEventListener('change', handleFileUpload);
    
    // Example buttons
    document.getElementById('exampleVulnBtn').addEventListener('click', () => loadExample('vulnerable'));
    document.getElementById('exampleSecureBtn').addEventListener('click', () => loadExample('secure'));
    
    // Theme toggle
    document.getElementById('themeToggle').addEventListener('click', toggleTheme);
    
    // Download report
    document.getElementById('downloadReportBtn').addEventListener('click', downloadReport);
}

// ===========================
// Analyze Code
// ===========================
async function analyzeCode() {
    const code = editor.getValue().trim();
    
    if (!code) {
        showToast('Please enter some code to analyze', 'error');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ code: code })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
            currentReport = data.report;
            showToast('Analysis complete!', 'success');
        } else {
            showToast('Analysis failed: ' + data.error, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Error analyzing code: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// ===========================
// Display Results
// ===========================
function displayResults(data) {
    const resultsSection = document.getElementById('resultsSection');
    resultsSection.style.display = 'block';
    
    // Update statistics
    document.getElementById('statTotal').textContent = data.statistics.total;
    document.getElementById('statHigh').textContent = data.statistics.high;
    document.getElementById('statMedium').textContent = data.statistics.medium;
    document.getElementById('statLow').textContent = data.statistics.low;
    
    // Display vulnerabilities
    const vulnsList = document.getElementById('vulnerabilitiesList');
    
    if (data.vulnerabilities.length === 0) {
        vulnsList.innerHTML = `
            <div style="text-align: center; padding: 3rem; color: var(--success-color);">
                <i class="fas fa-check-circle" style="font-size: 4rem; margin-bottom: 1rem;"></i>
                <h3>No vulnerabilities detected!</h3>
                <p>Your code looks secure. Great job! ✨</p>
            </div>
        `;
    } else {
        vulnsList.innerHTML = data.vulnerabilities.map(vuln => `
            <div class="vulnerability-item ${vuln.severity.toLowerCase()}">
                <div class="vuln-header">
                    <div class="vuln-title">
                        <i class="fas ${getSeverityIcon(vuln.severity)}"></i>
                        ${vuln.type}
                    </div>
                    <span class="severity-badge ${vuln.severity.toLowerCase()}">${vuln.severity}</span>
                </div>
                <div class="vuln-line">
                    <i class="fas fa-map-marker-alt"></i> Line ${vuln.line}
                </div>
                <div class="vuln-description">
                    ${vuln.description}
                </div>
                <div class="vuln-suggestion">
                    <strong>💡 Suggestion:</strong> ${vuln.suggestion}
                </div>
            </div>
        `).join('');
    }
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

// ===========================
// Helper Functions
// ===========================
function getSeverityIcon(severity) {
    switch(severity.toUpperCase()) {
        case 'HIGH':
            return 'fa-exclamation-circle';
        case 'MEDIUM':
            return 'fa-exclamation-triangle';
        case 'LOW':
            return 'fa-info-circle';
        default:
            return 'fa-question-circle';
    }
}

function clearEditor() {
    editor.setValue('');
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('fileName').textContent = 'No file loaded';
    currentReport = '';
    showToast('Editor cleared', 'success');
}

async function handleFileUpload(event) {
    const file = event.target.files[0];
    
    if (!file) return;
    
    showLoading(true);
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            editor.setValue(data.code);
            document.getElementById('fileName').textContent = data.filename;
            displayResults(data);
            currentReport = data.report;
            showToast('File loaded and analyzed!', 'success');
        } else {
            showToast('Upload failed: ' + data.error, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Error uploading file: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

async function loadExample(type) {
    showLoading(true);
    
    try {
        const response = await fetch('/examples');
        const examples = await response.json();
        
        editor.setValue(examples[type]);
        document.getElementById('fileName').textContent = `${type}_example.c`;
        showToast(`Loaded ${type} code example`, 'success');
        
        // Auto-analyze
        setTimeout(() => analyzeCode(), 500);
    } catch (error) {
        console.error('Error:', error);
        showToast('Error loading example', 'error');
    } finally {
        showLoading(false);
    }
}

function toggleTheme() {
    const body = document.body;
    const themeIcon = document.querySelector('#themeToggle i');
    
    body.classList.toggle('dark-mode');
    
    if (body.classList.contains('dark-mode')) {
        themeIcon.classList.remove('fa-moon');
        themeIcon.classList.add('fa-sun');
        editor.setOption('theme', 'monokai');
        localStorage.setItem('theme', 'dark');
    } else {
        themeIcon.classList.remove('fa-sun');
        themeIcon.classList.add('fa-moon');
        editor.setOption('theme', 'eclipse');
        localStorage.setItem('theme', 'light');
    }
}

function loadThemePreference() {
    const theme = localStorage.getItem('theme');
    if (theme === 'dark') {
        document.body.classList.add('dark-mode');
        document.querySelector('#themeToggle i').classList.replace('fa-moon', 'fa-sun');
        editor.setOption('theme', 'monokai');
    }
}

async function downloadReport() {
    if (!currentReport) {
        showToast('No report to download', 'error');
        return;
    }
    
    try {
        const response = await fetch('/download-report', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ report: currentReport })
        });
        
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `security_report_${Date.now()}.txt`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
            showToast('Report downloaded!', 'success');
        } else {
            showToast('Download failed', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Error downloading report', 'error');
    }
}

function showLoading(show) {
    const overlay = document.getElementById('loadingOverlay');
    if (show) {
        overlay.classList.add('active');
    } else {
        overlay.classList.remove('active');
    }
}

function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}
