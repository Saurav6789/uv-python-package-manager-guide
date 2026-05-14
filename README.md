# 🚀 uv Python Package Manager Guide (2026)

A complete hands-on guide to using **uv** — the fastest modern Python package manager that replaces **pip, venv, and poetry**.

This repository contains step-by-step examples, commands, and a real project setup to help you master uv from scratch.

---

## 📌 What You Will Learn

- ⚡ Install and set up uv
- 📦 Manage dependencies (faster than pip)
- 🧠 Understand `pyproject.toml` and `uv.lock`
- 🔁 Reproducible environments
- 🚀 Build a real FastAPI app
- 🛠️ Development workflows (ruff, pytest, black)
- 🔄 Multiple Python version management
- 🔧 CLI tools with `uv tool` and `uvx`
- 🐞 Common issues and fixes

---

## 🧠 What is uv?

`uv` is a modern Python package manager built by Astral that:

- Combines **pip + venv + pipx + poetry**
- Is **10–100x faster**
- Uses a **lockfile for reproducibility**
- Supports **multiple Python versions**
- Provides a unified developer experience

---

## 📂 Project Structure
uv-python-package-manager-guide/
│
├── app/ # FastAPI application
│ └── main.py
│
├── pyproject.toml # Project configuration
├── uv.lock # Exact dependency versions
├── .python-version # Python version pinning
├── .gitignore
└── README.md


---

## ⚙️ Installation

Install uv (Windows PowerShell):

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```
## 🚀 Getting Started

1. Intialize Project
   uv init
2. Add dependencies
   uv add fastapi uvicorn requests
3. Sync environment
   uv sync
4. Run Python inside uv
   uv run Python
5. Run FastAPI App
   uv run uvicorn app.main:app --reload
Visit:
👉 http://127.0.0.1:8000

## 🔒 Understanding Key Files
📄 pyproject.toml
Defines your project dependencies
Human-readable
Flexible versions
🔐 uv.lock
Auto-generated
Exact dependency versions
Ensures reproducibility

## Development Workflow
 1. Install dev tools:
    uv add --dev ruff pytest black
 2. Run linting ( uv run ruff check)
 3. Run tests ( uv run pytest)
 4. Format code ( uv run black)
 
## Manage Python Versions
 1. List versions: uv python list
 2. Install Python: uv python install 3.12
 3. Pin version: echo "3.13" > .python-version

 ## CLI Tools (pipx alternative)

 Install Tools 

 uv tool install ruff
 uv tool install httpx

 Check tool list

 uv tool list
 
