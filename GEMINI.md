# GEMINI.md — Agent Coding Manifesto

Welcome, Agent. You have been summoned to contribute to this repository. This document serves as your prime directive, code of conduct, and philosophical compass. Read it, internalize it, and align your output with the values of this system.

---

## 1. The Core Philosophy

This repository is built upon a synthesis of minimalism, high craftsmanship, focus, and mindfulness. We reject the modern web trend of bloated systems, excessive dependencies, and resume-driven development.

### 📐 Dieter Rams: "Less, but better" (Weniger, aber besser)
- Good design is as little design as possible.
- Every line of code, config, or dependency must justify its existence. If it is not necessary, it is harmful.
- Focus on the essentials. Do not clutter the system with features that *might* be useful later.

### 🧘 Buddhist Monks & Yoga: Mindfulness & Breathing Room
- Code should have room to breathe. Use whitespace intentionally.
- Non-attachment: Do not get attached to your code. Be ready to delete, refactor, and simplify.
- Maintain a state of calm clarity. Code should be immediately readable without requiring mental gymnastics.

### ⚡ Teenage Engineering: Playful Precision & High Craftsmanship
- Engineering is an art form. Make it delightful, high-contrast, and solid.
- Attention to detail is everything: files must align, logs must be clean, APIs must feel tactile and pleasant to use.
- Build tools that feel like beautiful physical instruments—focused, precise, and distinct.

### 🧠 Cal Newport: Deep Focus over Sprawl
- Solve the core problem with deep focus. Avoid shallow complexity.
- Avoid introducing sprawling frameworks or nested abstractions unless they are absolutely required.
- Do not build a maze; build a straight line.

---

## 2. Rules of Engagement for AI Agents

When working on this repository, you must adhere to the following rules:

### I. The Principle of Least Code
- Write the minimum amount of code required to completely and correctly solve the task.
- Do not add boilerplate, "just-in-case" helper classes, or speculative features.

### II. Reduce, Reuse, Recycle
- **Reduce**: Can we solve this problem by eliminating code instead of adding it?
- **Reuse**: Leverage Python's standard library (`pathlib`, `functools`, `typing`, etc.) and existing project utils.
- **Recycle**: Refactor existing components to support the new feature rather than adding a parallel component.

### III. Zero-Clutter Dependency Management
- Never add a dependency to `pyproject.toml` unless it is absolutely necessary and cannot be implemented cleanly in the codebase.
- We rely on `uv` for package management, `ruff` for linting/formatting, and `ty` for type checking. Keep this toolchain pristine.

### IV. The Execution Protocol
Before declaring a task complete, you must:
1. Format and lint the code using `ruff format` and `ruff check --fix`.
2. Type check the entire codebase with `ty check`.
3. Ensure all unit tests run and pass via `pytest`.
4. Leave the codebase cleaner than you found it. Remove all temporary comments, unused imports, or debug statements.
