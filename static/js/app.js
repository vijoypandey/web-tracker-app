// Web Tracker Application JavaScript

class WebTrackerApp {
    constructor() {
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadPhrases();
    }

    setupEventListeners() {
        // Add phrase form submission
        document.getElementById('addPhraseForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.addPhrase();
        });
    }

    async addPhrase() {
        const phrase = document.getElementById('phrase').value.trim();
        const email = document.getElementById('email').value.trim();

        if (!phrase || !email) {
            this.showToast('Please fill in all fields', 'error');
            return;
        }

        try {
            const response = await fetch('/add_phrase', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ phrase, email })
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
                document.getElementById('addPhraseForm').reset();
                this.loadPhrases();
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error adding phrase', 'error');
            console.error('Error:', error);
        }
    }

    async loadPhrases() {
        this.showLoading(true);

        try {
            const response = await fetch('/phrases');
            const phrases = await response.json();

            this.displayPhrases(phrases);
        } catch (error) {
            this.showToast('Error loading phrases', 'error');
            console.error('Error:', error);
        } finally {
            this.showLoading(false);
        }
    }

    displayPhrases(phrases) {
        const phrasesList = document.getElementById('phrasesList');
        const emptyState = document.getElementById('emptyState');

        if (phrases.length === 0) {
            phrasesList.innerHTML = '';
            emptyState.classList.remove('d-none');
            return;
        }

        emptyState.classList.add('d-none');
        
        phrasesList.innerHTML = phrases.map(phrase => this.createPhraseCard(phrase)).join('');
        
        // Add event listeners to new cards
        this.setupCardEventListeners();
    }

    createPhraseCard(phrase) {
        const statusClass = phrase.active ? 'active' : 'inactive';
        const statusText = phrase.active ? 'Active' : 'Inactive';
        const addedDate = new Date(phrase.added_date).toLocaleDateString();

        return `
            <div class="phrase-card card fade-in" data-phrase="${phrase.phrase}">
                <div class="card-header d-flex justify-content-between align-items-center">
                    <div>
                        <span class="status-indicator ${statusClass}"></span>
                        <strong>${phrase.phrase}</strong>
                    </div>
                    <span class="phrase-status ${statusClass}">${statusText}</span>
                </div>
                <div class="card-body">
                    <div class="phrase-title">${phrase.phrase}</div>
                    <div class="phrase-email">
                        <i class="fas fa-envelope"></i> ${phrase.email}
                    </div>
                    <div class="phrase-meta">
                        <span class="phrase-date">
                            <i class="fas fa-calendar"></i> Added: ${addedDate}
                        </span>
                    </div>
                    <div class="phrase-actions">
                        <button class="btn btn-sm btn-outline-primary" onclick="app.togglePhrase('${phrase.phrase}')">
                            <i class="fas fa-toggle-on"></i> ${phrase.active ? 'Deactivate' : 'Activate'}
                        </button>
                        <button class="btn btn-sm btn-outline-info" onclick="app.manualTrack('${phrase.phrase}')">
                            <i class="fas fa-search"></i> Track Now
                        </button>
                        <button class="btn btn-sm btn-outline-secondary" onclick="app.viewResults('${phrase.phrase}')">
                            <i class="fas fa-chart-bar"></i> View Results
                        </button>
                        <button class="btn btn-sm btn-outline-danger" onclick="app.deletePhrase('${phrase.phrase}')">
                            <i class="fas fa-trash"></i> Delete
                        </button>
                    </div>
                </div>
            </div>
        `;
    }

    setupCardEventListeners() {
        // Add any additional event listeners for cards if needed
    }

    async togglePhrase(phrase) {
        try {
            const response = await fetch('/toggle_phrase', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ phrase })
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
                this.loadPhrases();
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error toggling phrase', 'error');
            console.error('Error:', error);
        }
    }

    async deletePhrase(phrase) {
        if (!confirm(`Are you sure you want to delete the phrase "${phrase}"?`)) {
            return;
        }

        try {
            const response = await fetch('/delete_phrase', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ phrase })
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
                this.loadPhrases();
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error deleting phrase', 'error');
            console.error('Error:', error);
        }
    }

    async manualTrack(phrase) {
        this.showToast(`Tracking phrase: "${phrase}"...`, 'info');

        try {
            const response = await fetch('/manual_track', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ phrase })
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
                this.showResults(phrase, data.results);
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error tracking phrase', 'error');
            console.error('Error:', error);
        }
    }

    async viewResults(phrase) {
        try {
            const response = await fetch(`/results/${encodeURIComponent(phrase)}`);
            const results = await response.json();
            
            this.showResults(phrase, results);
        } catch (error) {
            this.showToast('Error loading results', 'error');
            console.error('Error:', error);
        }
    }

    showResults(phrase, results) {
        const modal = new bootstrap.Modal(document.getElementById('resultsModal'));
        const modalTitle = document.getElementById('resultsModalTitle');
        const modalBody = document.getElementById('resultsModalBody');

        modalTitle.textContent = `Results for "${phrase}"`;

        if (results && results.length > 0) {
            const resultsHtml = results.map(result => `
                <div class="result-item">
                    <div class="result-title">${result.title || 'No title'}</div>
                    <div class="result-source">
                        <i class="fas fa-newspaper"></i> ${result.source || 'Unknown source'}
                    </div>
                    ${result.description ? `<div class="result-description">${result.description}</div>` : ''}
                    ${result.url ? `<div><a href="${result.url}" target="_blank" class="result-link">
                        <i class="fas fa-external-link-alt"></i> Read Article
                    </a></div>` : ''}
                </div>
            `).join('');

            modalBody.innerHTML = `
                <div class="results-container">
                    <p class="text-muted mb-3">Found ${results.length} articles:</p>
                    ${resultsHtml}
                </div>
            `;
        } else {
            modalBody.innerHTML = `
                <div class="text-center text-muted">
                    <i class="fas fa-search fa-2x mb-3"></i>
                    <p>No articles found for this phrase.</p>
                </div>
            `;
        }

        modal.show();
    }

    async testEmailConfig() {
        this.showToast('Testing email configuration...', 'info');

        try {
            const response = await fetch('/test_email', {
                method: 'POST'
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error testing email configuration', 'error');
            console.error('Error:', error);
        }
    }

    async runManualTracking() {
        this.showToast('Running manual tracking for all phrases...', 'info');

        try {
            const response = await fetch('/run_manual_tracking', {
                method: 'POST'
            });

            const data = await response.json();

            if (response.ok) {
                this.showToast(data.message, 'success');
            } else {
                this.showToast(data.error, 'error');
            }
        } catch (error) {
            this.showToast('Error running manual tracking', 'error');
            console.error('Error:', error);
        }
    }

    showLoading(show) {
        const loadingSpinner = document.getElementById('loadingSpinner');
        const phrasesList = document.getElementById('phrasesList');
        const emptyState = document.getElementById('emptyState');

        if (show) {
            loadingSpinner.classList.remove('d-none');
            phrasesList.classList.add('d-none');
            emptyState.classList.add('d-none');
        } else {
            loadingSpinner.classList.add('d-none');
            phrasesList.classList.remove('d-none');
        }
    }

    showToast(message, type = 'info') {
        const toast = document.getElementById('toast');
        const toastTitle = document.getElementById('toastTitle');
        const toastBody = document.getElementById('toastBody');

        // Set title and icon based on type
        let title = 'Notification';
        let icon = 'fas fa-info-circle';

        switch (type) {
            case 'success':
                title = 'Success';
                icon = 'fas fa-check-circle';
                break;
            case 'error':
                title = 'Error';
                icon = 'fas fa-exclamation-circle';
                break;
            case 'warning':
                title = 'Warning';
                icon = 'fas fa-exclamation-triangle';
                break;
        }

        toastTitle.innerHTML = `<i class="${icon} me-2"></i>${title}`;
        toastBody.textContent = message;

        // Add appropriate classes for styling
        toast.className = `toast ${type}`;

        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();
    }
}

// Global functions for onclick handlers
function refreshPhrases() {
    app.loadPhrases();
}

function testEmailConfig() {
    app.testEmailConfig();
}

function runManualTracking() {
    app.runManualTracking();
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.app = new WebTrackerApp();
}); 