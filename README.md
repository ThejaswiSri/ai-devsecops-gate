# AI DevSecOps Gate

An automated pull-request security gate built with **FastAPI**, **Bandit**, **Ruff**, and **Google Gemini AI**. It intercepts GitHub pull request webhooks, verifies payload authenticity via **HMAC-SHA256**, runs static security analysis, posts AI-generated remediation guidance, and enforces merge-blocking **GitHub Commit Status checks**.

- **Live Service:** `https://ai-devsecops-gate.onrender.com`
- **Live Demo PR:** [Pull Request #1 — Automated Vulnerability Detection & Merge Block](https://github.com/ThejaswiSri/ai-devsecops-gate/pull/1)

---

## Architecture & Pipeline Flow

```text
GitHub Pull Request Event
         │
         ▼  (POST /webhook + X-Hub-Signature-256)
FastAPI Security Gate (Render)
         │
         ├──► 1. HMAC-SHA256 Signature Verification
         ├──► 2. Unified Diff Parser (Extracts added Python code)
         ├──► 3. Static Security Analysis (Bandit + Ruff)
         ├──► 4. Gemini AI Triage (Risk Explanation, Secure Fix, Priority)
         └──► 5. GitHub REST API Integration
                  ├── Posts inline PR review comment
                  └── Sets commit status check ('failure' / 'success')