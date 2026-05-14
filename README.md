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

