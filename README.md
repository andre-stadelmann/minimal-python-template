# 📐 Minimal Python Template

[![CI](https://github.com/<OWNER>/<REPOSITORY>/actions/workflows/ci.yml/badge.svg)](https://github.com/<OWNER>/<REPOSITORY>/actions/workflows/ci.yml)

A highly-crafted, minimalist GitHub template for modern Python projects. Designed for speed, precision, and focus.

Powered by the modern Astral toolchain: **uv** for project management, **ruff** for formatting & linting, and **ty** for static type analysis.

---

## 🧘 Philosophy

Inspired by the design principles of **Dieter Rams** ("Less, but better"), the deep-work ethics of **Cal Newport**, the physical precision of **Teenage Engineering**, and the mindfulness of **Buddhist Monks**:
*   **Minimalism**: Zero boilerplate. Every line of code must justify its existence.
*   **Purity**: High-contrast, tactile design, and clean separations.
*   **Speed**: Zero-cost, instantaneous developer loop powered entirely by Rust-based tools.

For human developers, see the [MANIFESTO.md](MANIFESTO.md) to understand the core vision and spiritual setting of this repository.
For AI agents contributing to this codebase, see the [GEMINI.md](GEMINI.md) rules of engagement.

---

## 📦 Directory Structure

```
github_template/
├── .github/workflows/
│   └── ci.yml             # Fast CI checks via setup-uv
├── src/
│   └── minimal/
│       ├── __init__.py    # Module export definition
│       └── core.py        # Core application logic
├── tests/
│   ├── __init__.py
│   └── test_core.py       # Pytest suite
├── .gitignore
├── GEMINI.md              # Agent rules of engagement
├── MANIFESTO.md           # Developer philosophy and spiritual vision
├── pyproject.toml         # Central tool configurations
└── README.md              # This guide
```

---

## 🚀 Quickstart

Ensure you have [uv](https://github.com/astral-sh/uv) installed, then run the following commands:

### 1. Bootstrap the project
Create the virtual environment and sync dependencies:
```bash
uv sync
```

### 2. Run checks locally
We use Ruff and Ty for rapid, local verification:
```bash
# Run lint checks
uv run ruff check

# Format source code
uv run ruff format

# Type check via Astral's ty
uv run ty check

# Run the test suite
uv run pytest
```

---

## 🛠️ Editor Setup

### VS Code
To get the most out of the modern Astral stack, we recommend installing:
- [Ruff extension](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)
- [Ty extension](https://marketplace.visualstudio.com/items?itemName=astral-sh.ty-vscode) (for high-speed type checking and language server diagnostics)

---

*Crafted with precision by André Stadelmann.*

