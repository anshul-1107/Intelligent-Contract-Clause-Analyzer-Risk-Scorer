// ============================================================
// ClauseGuard AI — Contract Clause Analyzer & Risk Scorer
// Complete Application Logic (Vanilla JS)
// ============================================================

// ===== STATE =====
const state = {
    apiKeySet: false,
    currentDoc: null,
    currentAnalysis: null,
    chatMessages: [],
    isDemo: false,
    isLoading: false
};

// ===== DEMO DATA =====
const DEMO_DATA = {
    document: {
        id: 'demo-001',
        filename: 'Sample_Software_License_Agreement.pdf',
        type: 'PDF',
        size: '245 KB',
        pages: 12
    },
    analysis: {
        overall_risk_score: 6.8,
        risk_level: 'MEDIUM-HIGH',
        summary: 'This Software License Agreement contains several clauses that warrant attention. The liability limitation is heavily one-sided, favoring the licensor. The termination clause allows unilateral termination without cause with only 15 days notice. The indemnification obligations are broad and could expose the licensee to significant financial risk. Payment terms are standard, but the auto-renewal clause lacks adequate notice provisions. Overall, this contract presents moderate-to-high risk and should be reviewed by legal counsel before signing.',
        clauses: [
            {
                id: 1,
                category: 'termination',
                text: 'Either party may terminate this Agreement at any time, for any reason or no reason, by providing fifteen (15) calendar days written notice to the other party. Upon termination, Licensee shall immediately cease all use of the Software and destroy all copies.',
                risk_score: 7,
                risk_level: 'HIGH',
                justification: 'The 15-day notice period is unusually short for enterprise software agreements (industry standard is 30-90 days). Additionally, the unilateral termination without cause provision creates significant business continuity risks.'
            },
            {
                id: 2,
                category: 'liability',
                text: 'IN NO EVENT SHALL LICENSOR BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, REGARDLESS OF THE CAUSE OF ACTION OR THE THEORY OF LIABILITY, EVEN IF LICENSOR HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. LICENSOR\'S TOTAL LIABILITY SHALL NOT EXCEED THE FEES PAID IN THE TWELVE (12) MONTHS PRECEDING THE CLAIM.',
                risk_score: 8,
                risk_level: 'HIGH',
                justification: 'The liability cap is limited to only 12 months of fees, which is below market standard (typically 24 months or total contract value). The broad exclusion of all consequential damages could leave the licensee without recourse for significant data loss or business interruption.'
            },
            {
                id: 3,
                category: 'payment',
                text: 'Licensee shall pay all fees within thirty (30) days of invoice date. Late payments shall accrue interest at the rate of 1.5% per month or the maximum rate permitted by law. Licensor reserves the right to suspend access to the Software for any overdue amounts exceeding 15 days.',
                risk_score: 5,
                risk_level: 'MEDIUM',
                justification: 'The 1.5% monthly interest rate (18% annually) is above market average but not uncommon. The right to suspend access after only 15 days of overdue payment is aggressive and could disrupt business operations.'
            },
            {
                id: 4,
                category: 'confidentiality',
                text: 'Both parties agree to maintain the confidentiality of all proprietary information disclosed during the term of this Agreement. This obligation shall survive termination for a period of five (5) years. Confidential Information does not include information that is publicly available or independently developed.',
                risk_score: 3,
                risk_level: 'LOW',
                justification: 'Standard confidentiality clause with reasonable 5-year survival period. Exceptions are well-defined and consistent with industry norms. The mutual obligation structure is favorable.'
            },
            {
                id: 5,
                category: 'indemnity',
                text: 'Licensee shall indemnify, defend, and hold harmless Licensor from any and all claims, damages, losses, and expenses (including reasonable attorneys\' fees) arising from Licensee\'s use of the Software, violation of this Agreement, or infringement of any third-party rights.',
                risk_score: 9,
                risk_level: 'CRITICAL',
                justification: 'This is a one-sided indemnification clause that places all risk on the licensee. There is no reciprocal indemnification from the licensor for IP infringement claims. The broad scope ("any and all claims") could expose the licensee to unlimited liability. This is a significant red flag.'
            },
            {
                id: 6,
                category: 'ip',
                text: 'All intellectual property rights in the Software, including any modifications, improvements, or derivative works, shall remain the exclusive property of Licensor. Licensee is granted a non-exclusive, non-transferable license to use the Software solely for internal business purposes.',
                risk_score: 4,
                risk_level: 'LOW',
                justification: 'Standard IP ownership clause for a software license. The retention of rights to modifications and derivative works is common but worth noting — any customizations developed by the licensee would belong to the licensor.'
            },
            {
                id: 7,
                category: 'force_majeure',
                text: 'Neither party shall be liable for any failure or delay in performing its obligations under this Agreement due to circumstances beyond its reasonable control, including but not limited to acts of God, war, terrorism, pandemic, natural disaster, or government action.',
                risk_score: 2,
                risk_level: 'LOW',
                justification: 'Standard force majeure clause with a comprehensive list of qualifying events. The inclusion of "pandemic" is now industry standard post-2020. This clause adequately protects both parties.'
            },
            {
                id: 8,
                category: 'dispute',
                text: 'Any dispute arising under this Agreement shall be resolved through binding arbitration administered by the American Arbitration Association in accordance with its Commercial Arbitration Rules. The arbitration shall take place in San Francisco, California. Each party shall bear its own costs of arbitration.',
                risk_score: 6,
                risk_level: 'MEDIUM',
                justification: 'Mandatory binding arbitration limits the licensee\'s ability to pursue claims in court. The specified location (San Francisco) may be inconvenient and costly for parties not based in that area. However, arbitration can be faster and more cost-effective than litigation.'
            }
        ]
    },
    qa: {
        'risk': { answer: 'The key risks in this contract are:\n\n1. **One-sided indemnification** (Risk Score: 9/10) — The licensee bears all indemnification obligations with no reciprocal protection from the licensor.\n\n2. **Limited liability cap** (Risk Score: 8/10) — The licensor\'s liability is capped at only 12 months of fees, which is below industry standard.\n\n3. **Short termination notice** (Risk Score: 7/10) — Only 15 days notice is required for termination, creating business continuity risks.\n\n4. **Aggressive payment terms** (Risk Score: 5/10) — 18% annual interest on late payments with potential service suspension after just 15 days.', sources: ['Clause 5 (Indemnity)', 'Clause 2 (Liability)', 'Clause 1 (Termination)'] },
        'termination': { answer: 'The termination clause (Clause 1) allows **either party to terminate at any time, for any reason or no reason**, with only **15 calendar days written notice**.\n\nUpon termination, the licensee must immediately cease all use and destroy all copies of the software.\n\n⚠️ **Risk Assessment:** The 15-day notice period is unusually short. Industry standard for enterprise software is typically 30-90 days. This creates significant business continuity risk as you would need to find and implement an alternative solution within 15 days.', sources: ['Clause 1 (Termination)'] },
        'liability': { answer: 'The liability structure in this agreement is **heavily one-sided in favor of the licensor**:\n\n• **Excluded damages:** All indirect, incidental, special, consequential, and punitive damages are excluded\n• **Liability cap:** Limited to fees paid in the 12 months preceding the claim\n• **Industry comparison:** Standard enterprise agreements typically cap liability at 24 months of fees or total contract value\n\nThis means if the software causes significant data loss or business interruption, your recourse would be limited to recovering at most 12 months of license fees.', sources: ['Clause 2 (Liability)'] },
        'payment': { answer: 'The payment terms require:\n\n• **Payment window:** 30 days from invoice date\n• **Late payment interest:** 1.5% per month (18% annually)\n• **Service suspension:** The licensor can suspend access for amounts overdue by more than 15 days\n\nThe 30-day payment window is standard. However, the 18% annual interest rate is above average, and the 15-day suspension trigger is aggressive compared to the typical 30-60 day grace period in similar agreements.', sources: ['Clause 3 (Payment)'] },
        'confidentiality': { answer: 'The confidentiality provisions are **mutual and well-balanced**:\n\n• **Scope:** All proprietary information disclosed during the Agreement\n• **Duration:** Survives termination for 5 years\n• **Exceptions:** Publicly available info and independently developed material\n\nThis is a standard confidentiality clause consistent with industry norms. The 5-year survival period and mutual obligation structure are reasonable and protective for both parties.', sources: ['Clause 4 (Confidentiality)'] },
        'non-standard': { answer: 'Several non-standard terms were identified:\n\n1. **One-sided indemnification** — Licensee bears all indemnification without reciprocal protection (non-standard for enterprise agreements)\n2. **15-day termination notice** — Significantly below the 30-90 day industry standard\n3. **IP rights on modifications** — Licensor retains rights to all modifications and derivative works created by the licensee\n4. **Mandatory San Francisco arbitration** — Location-specific arbitration may be inconvenient\n5. **15-day suspension trigger** — Access suspension after just 15 days of overdue payment is aggressive', sources: ['Clause 5 (Indemnity)', 'Clause 1 (Termination)', 'Clause 6 (IP)', 'Clause 8 (Dispute)', 'Clause 3 (Payment)'] },
    }
};

const SUGGESTED_QUESTIONS = [
    'What are the key risks?',
    'Summarize the termination clause',
    'What is the liability cap?',
    'Are there any non-standard terms?',
    'What is the payment schedule?'
];

// ===== DOM REFERENCES =====
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => document.querySelectorAll(sel);

// ===== API LAYER =====
const API = {
    baseUrl: '',

    async _fetch(url, options = {}) {
        try {
            const res = await fetch(`${this.baseUrl}${url}`, {
                headers: { 'Content-Type': 'application/json', ...options.headers },
                ...options
            });
            if (!res.ok) {
                const err = await res.json().catch(() => ({ detail: res.statusText }));
                throw new Error(err.detail || `Request failed (${res.status})`);
            }
            return await res.json();
        } catch (e) {
            if (e.name === 'TypeError' && e.message.includes('fetch')) {
                throw new Error('Cannot connect to server. Please ensure the backend is running.');
            }
            throw e;
        }
    },

    async upload(file) {
        const formData = new FormData();
        formData.append('file', file);
        const res = await fetch(`${this.baseUrl}/api/upload`, {
            method: 'POST',
            body: formData
        });
        if (!res.ok) {
            const err = await res.json().catch(() => ({ detail: res.statusText }));
            throw new Error(err.detail || 'Upload failed');
        }
        return await res.json();
    },

    async analyze(docId) {
        return this._fetch(`/api/analyze/${docId}`, { method: 'POST' });
    },

    async query(question, docId) {
        return this._fetch('/api/query', {
            method: 'POST',
            body: JSON.stringify({ question, doc_id: docId })
        });
    },

    async loadDemo() {
        try {
            return await this._fetch('/api/demo');
        } catch {
            // If backend not available, use local demo data
            return DEMO_DATA;
        }
    },

    async setApiKey(key) {
        return this._fetch('/api/settings/api-key', {
            method: 'POST',
            body: JSON.stringify({ api_key: key })
        });
    },

    async getApiKeyStatus() {
        try {
            return await this._fetch('/api/settings/api-key/status');
        } catch {
            return { configured: false };
        }
    }
};

// ===== UI RENDERING =====
const UI = {

    showSection(sectionId) {
        if (sectionId === 'hero') {
            $('#hero-section').classList.remove('hidden');
            $('#analysis-section').classList.add('hidden');
            $('#qa-section').classList.add('hidden');
        } else if (sectionId === 'analysis') {
            $('#hero-section').classList.add('hidden');
            $('#analysis-section').classList.remove('hidden');
            $('#qa-section').classList.remove('hidden');
            // Scroll to top of analysis
            $('#analysis-section').scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    },

    renderAnalysis(data) {
        const { analysis, document: doc } = data;

        // Document info
        if (doc) {
            $('#doc-filename').textContent = doc.filename || '—';
            $('#doc-type').textContent = doc.type || '—';
            $('#doc-size').textContent = doc.size || '—';
            $('#doc-pages').textContent = doc.pages ? `${doc.pages} pages` : '—';
        }

        // Overall risk gauge
        this.renderRiskGauge(analysis.overall_risk_score, 'risk-gauge');

        // Risk distribution
        this.renderRiskDistribution(analysis.clauses);

        // Clauses
        const container = $('#clauses-container');
        container.innerHTML = '';
        analysis.clauses.forEach((clause, i) => {
            const card = this.renderClauseCard(clause, i);
            container.appendChild(card);
        });
        $('#clause-count').textContent = analysis.clauses.length;

        // Summary
        if (analysis.summary) {
            $('#summary-card').classList.remove('hidden');
            $('#summary-text').textContent = analysis.summary;
        }

        // Suggested questions
        this.renderSuggestedQuestions();

        // Show sections
        this.showSection('analysis');
    },

    renderClauseCard(clause, index) {
        const card = document.createElement('div');
        card.className = 'clause-card';
        card.dataset.risk = clause.risk_level.toLowerCase();
        card.style.animationDelay = `${index * 0.08}s`;

        const riskClass = `risk-${clause.risk_level.toLowerCase()}`;
        const riskColor = this._getRiskColor(clause.risk_score);

        card.innerHTML = `
            <div class="clause-top">
                <span class="category-badge" data-cat="${clause.category}">${this._formatCategory(clause.category)}</span>
                <span class="risk-badge ${riskClass}">${clause.risk_level}</span>
            </div>
            <p class="clause-text">${this._escapeHtml(clause.text)}</p>
            <div class="clause-footer">
                <div class="mini-gauge">
                    <div class="mini-gauge-ring">
                        <svg viewBox="0 0 36 36">
                            <circle cx="18" cy="18" r="14" class="mini-gauge-bg"/>
                            <circle cx="18" cy="18" r="14" class="mini-gauge-fill"
                                style="stroke: ${riskColor}; stroke-dashoffset: ${88 - (clause.risk_score / 10) * 88}"
                            />
                        </svg>
                    </div>
                    <span class="mini-gauge-value" style="color: ${riskColor}">${clause.risk_score}/10</span>
                </div>
                <button class="justification-toggle" data-clause-id="${clause.id}" aria-expanded="false">
                    Details
                    <svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
                        <polyline points="4 6 8 10 12 6"/>
                    </svg>
                </button>
            </div>
            <div class="clause-justification" id="justification-${clause.id}">
                <p class="justification-text">${this._escapeHtml(clause.justification)}</p>
            </div>
        `;

        return card;
    },

    renderRiskGauge(score, containerId) {
        const circumference = 2 * Math.PI * 85; // ~534
        const offset = circumference - (score / 10) * circumference;
        const color = this._getRiskColor(score);
        const level = this._getRiskLevel(score);

        const fill = $('#gauge-fill');
        const valueEl = $('#gauge-value');
        const levelEl = $('#gauge-level');

        fill.style.stroke = color;

        // Animate gauge
        requestAnimationFrame(() => {
            fill.style.strokeDashoffset = offset;
        });

        // Animate number
        this._animateValue(valueEl, 0, score, 1200);

        levelEl.textContent = level;
        levelEl.style.color = color;
    },

    renderRiskDistribution(clauses) {
        const dist = { LOW: 0, MEDIUM: 0, HIGH: 0, CRITICAL: 0 };
        clauses.forEach(c => {
            const lvl = c.risk_level.toUpperCase();
            if (dist.hasOwnProperty(lvl)) dist[lvl]++;
        });

        const total = clauses.length || 1;
        const container = $('#risk-distribution');
        container.innerHTML = '';

        const levels = [
            { key: 'LOW', color: 'var(--risk-low)', label: 'Low' },
            { key: 'MEDIUM', color: 'var(--risk-medium)', label: 'Medium' },
            { key: 'HIGH', color: 'var(--risk-high)', label: 'High' },
            { key: 'CRITICAL', color: 'var(--risk-critical)', label: 'Critical' }
        ];

        levels.forEach(level => {
            const pct = (dist[level.key] / total) * 100;
            const row = document.createElement('div');
            row.className = 'risk-dist-row';
            row.innerHTML = `
                <span class="risk-dist-label" style="color: ${level.color}">${level.label}</span>
                <div class="risk-dist-bar-track">
                    <div class="risk-dist-bar-fill" style="background: ${level.color}; width: 0%"></div>
                </div>
                <span class="risk-dist-count">${dist[level.key]}</span>
            `;
            container.appendChild(row);

            // Animate bar
            requestAnimationFrame(() => {
                setTimeout(() => {
                    row.querySelector('.risk-dist-bar-fill').style.width = `${pct}%`;
                }, 200);
            });
        });
    },

    addChatMessage(role, content, sources = []) {
        const container = $('#chat-messages');

        // Remove welcome message
        const welcome = container.querySelector('.chat-welcome');
        if (welcome) welcome.remove();

        // Remove typing indicator if present
        const typing = container.querySelector('.typing-indicator');
        if (typing) typing.remove();

        const bubble = document.createElement('div');
        bubble.className = `chat-bubble ${role}`;

        let html = this._formatMarkdown(content);
        if (sources && sources.length > 0) {
            html += `<div class="sources"><strong>Sources:</strong> ${sources.join(', ')}</div>`;
        }
        bubble.innerHTML = html;

        container.appendChild(bubble);
        container.scrollTop = container.scrollHeight;

        state.chatMessages.push({ role, content, sources });
    },

    showTypingIndicator() {
        const container = $('#chat-messages');
        const indicator = document.createElement('div');
        indicator.className = 'typing-indicator';
        indicator.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>';
        container.appendChild(indicator);
        container.scrollTop = container.scrollHeight;
    },

    showLoading(message = 'Processing...') {
        state.isLoading = true;
        const overlay = $('#loading-overlay');
        overlay.classList.remove('hidden');
        $('#loading-text').textContent = message;
    },

    hideLoading() {
        state.isLoading = false;
        $('#loading-overlay').classList.add('hidden');
    },

    showToast(message, type = 'info') {
        const container = $('#toast-container');
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;

        const icons = {
            success: '<svg class="toast-icon" viewBox="0 0 20 20" fill="currentColor"><path d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"/></svg>',
            error: '<svg class="toast-icon" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg>',
            info: '<svg class="toast-icon" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/></svg>'
        };

        toast.innerHTML = `${icons[type] || icons.info}<span>${message}</span>`;
        container.appendChild(toast);

        // Auto-dismiss
        setTimeout(() => {
            toast.classList.add('toast-exit');
            setTimeout(() => toast.remove(), 300);
        }, 4000);
    },

    renderSuggestedQuestions() {
        const container = $('#suggested-questions');
        container.innerHTML = '';
        SUGGESTED_QUESTIONS.forEach(q => {
            const chip = document.createElement('button');
            chip.className = 'question-chip';
            chip.textContent = q;
            chip.addEventListener('click', () => {
                $('#chat-input').value = q;
                handleSendQuestion();
            });
            container.appendChild(chip);
        });
    },

    updateStatusBadge() {
        const badge = $('#status-badge');
        if (state.isDemo) {
            badge.className = 'status-badge status-demo';
            badge.querySelector('.status-text').textContent = 'Demo Mode';
        } else if (state.apiKeySet) {
            badge.className = 'status-badge status-active';
            badge.querySelector('.status-text').textContent = 'API Key Set';
        } else {
            badge.className = 'status-badge status-demo';
            badge.querySelector('.status-text').textContent = 'No API Key';
        }
    },

    // ===== PRIVATE HELPERS =====

    _getRiskColor(score) {
        if (score <= 3) return 'var(--risk-low)';
        if (score <= 5) return 'var(--risk-medium)';
        if (score <= 7) return 'var(--risk-high)';
        return 'var(--risk-critical)';
    },

    _getRiskLevel(score) {
        if (score <= 3) return 'LOW RISK';
        if (score <= 5) return 'MEDIUM RISK';
        if (score <= 7) return 'HIGH RISK';
        return 'CRITICAL RISK';
    },

    _formatCategory(cat) {
        const names = {
            termination: 'Termination',
            liability: 'Liability',
            payment: 'Payment',
            confidentiality: 'Confidentiality',
            indemnity: 'Indemnity',
            ip: 'Intellectual Property',
            force_majeure: 'Force Majeure',
            dispute: 'Dispute Resolution',
            general: 'General'
        };
        return names[cat] || cat.charAt(0).toUpperCase() + cat.slice(1);
    },

    _escapeHtml(str) {
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    _formatMarkdown(text) {
        // Simple markdown: bold, italic, line breaks, bullets
        return text
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/^• /gm, '&bull; ')
            .replace(/\n/g, '<br>');
    },

    _animateValue(el, start, end, duration) {
        const startTime = performance.now();
        const isFloat = !Number.isInteger(end);

        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            // Ease out cubic
            const eased = 1 - Math.pow(1 - progress, 3);
            const current = start + (end - start) * eased;
            el.textContent = isFloat ? current.toFixed(1) : Math.round(current);
            if (progress < 1) requestAnimationFrame(update);
        }
        requestAnimationFrame(update);
    }
};

// ===== EVENT HANDLERS =====

function setupDragAndDrop() {
    const zone = $('#upload-zone');
    const fileInput = $('#file-input');

    ['dragenter', 'dragover'].forEach(evt => {
        zone.addEventListener(evt, e => {
            e.preventDefault();
            e.stopPropagation();
            zone.classList.add('dragover');
        });
    });

    ['dragleave', 'drop'].forEach(evt => {
        zone.addEventListener(evt, e => {
            e.preventDefault();
            e.stopPropagation();
            zone.classList.remove('dragover');
        });
    });

    zone.addEventListener('drop', e => {
        const file = e.dataTransfer.files[0];
        if (file) handleFileUpload(file);
    });

    zone.addEventListener('click', e => {
        if (e.target.id !== 'browse-btn' && !e.target.closest('#browse-btn')) {
            fileInput.click();
        }
    });

    zone.addEventListener('keydown', e => {
        if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            fileInput.click();
        }
    });

    $('#browse-btn').addEventListener('click', e => {
        e.stopPropagation();
        fileInput.click();
    });

    fileInput.addEventListener('change', e => {
        const file = e.target.files[0];
        if (file) handleFileUpload(file);
        fileInput.value = ''; // Reset so same file can be re-uploaded
    });
}

async function handleFileUpload(file) {
    // Validate file type
    const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
    const validExtensions = ['.pdf', '.docx', '.txt'];
    const ext = '.' + file.name.split('.').pop().toLowerCase();

    if (!validExtensions.includes(ext)) {
        UI.showToast('Unsupported file type. Please upload PDF, DOCX, or TXT files.', 'error');
        return;
    }

    try {
        UI.showLoading('Uploading document...');

        const uploadResult = await API.upload(file);
        state.currentDoc = {
            id: uploadResult.document_id || uploadResult.id,
            filename: file.name,
            type: ext.replace('.', '').toUpperCase(),
            size: formatFileSize(file.size),
            pages: uploadResult.pages || '—'
        };

        UI.showLoading('Extracting clauses & scoring risks...');

        const analysisResult = await API.analyze(state.currentDoc.id);
        state.currentAnalysis = analysisResult;
        state.isDemo = false;

        UI.hideLoading();
        UI.updateStatusBadge();
        UI.renderAnalysis({ analysis: analysisResult, document: state.currentDoc });
        UI.showToast('Analysis complete!', 'success');
    } catch (err) {
        UI.hideLoading();
        UI.showToast(err.message || 'Upload failed. Please try again.', 'error');
        console.error('Upload/analyze error:', err);
    }
}

async function handleDemo() {
    try {
        UI.showLoading('Loading demo contract...');

        // Small delay for UX feel
        await new Promise(r => setTimeout(r, 800));

        const demo = await API.loadDemo();
        state.isDemo = true;
        state.currentDoc = demo.document;
        state.currentAnalysis = demo.analysis;

        UI.hideLoading();
        UI.updateStatusBadge();
        UI.renderAnalysis(demo);
        UI.showToast('Demo loaded — explore a sample contract analysis!', 'info');
    } catch (err) {
        // Fallback to local demo data
        state.isDemo = true;
        state.currentDoc = DEMO_DATA.document;
        state.currentAnalysis = DEMO_DATA.analysis;

        UI.hideLoading();
        UI.updateStatusBadge();
        UI.renderAnalysis(DEMO_DATA);
        UI.showToast('Demo loaded (offline mode)', 'info');
    }
}

async function handleSendQuestion() {
    const input = $('#chat-input');
    const question = input.value.trim();
    if (!question) return;

    input.value = '';
    UI.addChatMessage('user', question);
    UI.showTypingIndicator();

    if (state.isDemo) {
        // Simulate delay
        await new Promise(r => setTimeout(r, 800 + Math.random() * 600));

        const response = getDemoAnswer(question);
        UI.addChatMessage('assistant', response.answer, response.sources);
    } else {
        try {
            const docId = state.currentDoc?.id;
            if (!docId) {
                UI.addChatMessage('assistant', 'Please upload a document first before asking questions.');
                return;
            }
            const result = await API.query(question, docId);
            UI.addChatMessage('assistant', result.answer, result.sources);
        } catch (err) {
            UI.addChatMessage('assistant', `Sorry, I encountered an error: ${err.message}. Please try again.`);
        }
    }
}

function getDemoAnswer(question) {
    const q = question.toLowerCase();

    // Fuzzy match against demo Q&A keys
    const keywords = {
        'risk': ['risk', 'risks', 'risky', 'dangerous', 'concern', 'issues', 'problems'],
        'termination': ['terminat', 'cancel', 'end', 'ending', 'exit'],
        'liability': ['liab', 'liable', 'cap', 'limit', 'damage'],
        'payment': ['pay', 'fee', 'cost', 'price', 'invoice', 'schedule'],
        'confidentiality': ['confident', 'secret', 'nda', 'private', 'proprietary'],
        'non-standard': ['non-standard', 'unusual', 'abnormal', 'atypical', 'unique', 'different']
    };

    for (const [key, words] of Object.entries(keywords)) {
        if (words.some(w => q.includes(w))) {
            return DEMO_DATA.qa[key] || { answer: 'I found relevant information, but the specific details aren\'t covered in the demo data.', sources: [] };
        }
    }

    return {
        answer: 'In demo mode, I can answer questions about the sample contract. Try asking about **termination**, **liability**, **payment terms**, **confidentiality**, **risks**, or **non-standard terms**.',
        sources: []
    };
}

function setupSettingsModal() {
    const modal = $('#settings-modal');
    const openBtn = $('#settings-btn');
    const closeBtn = $('#modal-close-btn');
    const saveBtn = $('#save-key-btn');
    const toggleBtn = $('#toggle-key-btn');
    const keyInput = $('#api-key-input');

    openBtn.addEventListener('click', () => {
        modal.classList.remove('hidden');
        updateModalStatus();
    });

    closeBtn.addEventListener('click', () => modal.classList.add('hidden'));
    modal.addEventListener('click', e => {
        if (e.target === modal) modal.classList.add('hidden');
    });

    // Show/hide toggle
    toggleBtn.addEventListener('click', () => {
        const isPassword = keyInput.type === 'password';
        keyInput.type = isPassword ? 'text' : 'password';
        toggleBtn.setAttribute('aria-label', isPassword ? 'Hide API key' : 'Show API key');
    });

    // Save key
    saveBtn.addEventListener('click', async () => {
        const key = keyInput.value.trim();
        if (!key) {
            UI.showToast('Please enter an API key.', 'error');
            return;
        }
        if (!key.startsWith('sk-')) {
            UI.showToast('Invalid API key format. Key should start with "sk-".', 'error');
            return;
        }

        try {
            saveBtn.textContent = 'Saving...';
            saveBtn.disabled = true;
            await API.setApiKey(key);
            state.apiKeySet = true;
            state.isDemo = false;
            UI.updateStatusBadge();
            updateModalStatus();
            UI.showToast('API key saved successfully!', 'success');
            keyInput.value = '';
        } catch (err) {
            UI.showToast(err.message || 'Failed to save API key.', 'error');
        } finally {
            saveBtn.textContent = 'Save Key';
            saveBtn.disabled = false;
        }
    });

    // Close on Escape
    document.addEventListener('keydown', e => {
        if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
            modal.classList.add('hidden');
        }
    });
}

function updateModalStatus() {
    const dot = $('#modal-status-dot');
    const text = $('#modal-status-text');
    if (state.apiKeySet) {
        dot.style.background = 'var(--risk-low)';
        text.textContent = 'API key is set';
        text.style.color = 'var(--risk-low)';
    } else {
        dot.style.background = 'var(--text-muted)';
        text.textContent = 'No API key set';
        text.style.color = 'var(--text-secondary)';
    }
}

function setupChatInput() {
    const input = $('#chat-input');
    const sendBtn = $('#send-btn');

    input.addEventListener('keydown', e => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendQuestion();
        }
    });

    sendBtn.addEventListener('click', () => handleSendQuestion());
}

function setupClauseToggle() {
    document.addEventListener('click', e => {
        const toggle = e.target.closest('.justification-toggle');
        if (!toggle) return;

        const clauseId = toggle.dataset.clauseId;
        const justification = $(`#justification-${clauseId}`);
        if (!justification) return;

        const isOpen = justification.classList.toggle('open');
        toggle.classList.toggle('open', isOpen);
        toggle.setAttribute('aria-expanded', isOpen);
    });
}

function setupNewUpload() {
    const btn = $('#new-upload-btn');
    if (btn) {
        btn.addEventListener('click', () => {
            state.currentDoc = null;
            state.currentAnalysis = null;
            state.chatMessages = [];
            state.isDemo = false;
            UI.showSection('hero');
            UI.updateStatusBadge();
        });
    }
}

function setupExport() {
    $('#export-btn').addEventListener('click', () => {
        if (!state.currentAnalysis) {
            UI.showToast('No analysis to export.', 'error');
            return;
        }

        const report = generateReport();
        const blob = new Blob([report], { type: 'text/markdown' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `ClauseGuard_Report_${state.currentDoc?.filename || 'analysis'}.md`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);

        UI.showToast('Report exported!', 'success');
    });
}

function generateReport() {
    const doc = state.currentDoc;
    const analysis = state.currentAnalysis;
    const now = new Date().toLocaleString();

    let md = `# ClauseGuard AI — Contract Analysis Report\n\n`;
    md += `**Generated:** ${now}\n\n`;
    md += `---\n\n`;

    if (doc) {
        md += `## Document Information\n\n`;
        md += `| Field | Value |\n|-------|-------|\n`;
        md += `| Filename | ${doc.filename} |\n`;
        md += `| Type | ${doc.type} |\n`;
        md += `| Size | ${doc.size} |\n`;
        md += `| Pages | ${doc.pages} |\n\n`;
    }

    md += `## Overall Risk Assessment\n\n`;
    md += `- **Overall Risk Score:** ${analysis.overall_risk_score} / 10\n`;
    md += `- **Risk Level:** ${analysis.risk_level}\n\n`;

    if (analysis.summary) {
        md += `## Summary\n\n${analysis.summary}\n\n`;
    }

    md += `## Extracted Clauses\n\n`;
    analysis.clauses.forEach((clause, i) => {
        md += `### ${i + 1}. ${UI._formatCategory(clause.category)} (Risk: ${clause.risk_score}/10 — ${clause.risk_level})\n\n`;
        md += `> ${clause.text}\n\n`;
        md += `**Risk Justification:** ${clause.justification}\n\n`;
        md += `---\n\n`;
    });

    if (state.chatMessages.length > 0) {
        md += `## Q&A Session\n\n`;
        state.chatMessages.forEach(msg => {
            const role = msg.role === 'user' ? '**You**' : '**ClauseGuard AI**';
            md += `${role}: ${msg.content}\n\n`;
        });
    }

    md += `\n---\n*Report generated by ClauseGuard AI*\n`;
    return md;
}

// ===== UTILITY =====

function formatFileSize(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
}

// ===== INITIALIZATION =====

async function init() {
    setupDragAndDrop();
    setupSettingsModal();
    setupChatInput();
    setupClauseToggle();
    setupNewUpload();
    setupExport();

    // Check API key status
    try {
        const status = await API.getApiKeyStatus();
        state.apiKeySet = status.configured || false;
    } catch {
        state.apiKeySet = false;
    }
    UI.updateStatusBadge();

    // Demo button
    $('#demo-btn').addEventListener('click', handleDemo);
}

document.addEventListener('DOMContentLoaded', init);
