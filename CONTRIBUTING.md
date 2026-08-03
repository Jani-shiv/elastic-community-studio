# Contributing to Elastic Community Studio

First off, thank you for considering contributing to the **Elastic Community Studio**! It's people like you that make the Elastic Community so great.

## 🧠 Philosophy

This project is not a random collection of prompts. It is a strictly governed **Design Operating System**. When you contribute, you are contributing to an enterprise-grade framework. Ensure all contributions adhere to the standards outlined in our `agent/agent.md`.

## 🛠 How to Contribute

### 1. Adding a New Skill
Skills live in the `skills/` directory. Each skill must:
- Solve exactly **one** problem (e.g., `qr_skill.md`, `speaker_skill.md`).
- Follow the standard skill template structure.
- Include rules for spatial placement, typography, and edge cases.
- Not conflict with existing skills.

### 2. Creating Prompt Templates
Templates live in the `templates/` directory and orchestrate skills.
- Use explicit JSON references.
- Ensure the template covers all required asset sizes (1:1, 4:5, 16:9).

### 3. Modifying the Schema
If you need to change how data is input, you must update the JSON schemas in `schemas/`. All changes must be backward compatible unless approved for a major release.

## 🚀 Pull Request Process

1. Fork the repo and create your branch from `main`.
2. If you've added code/prompts, add examples in the `examples/` folder.
3. Ensure your documentation is updated.
4. Issue that pull request!

## 💬 Community

Join the discussion on the Elastic Community Slack. Let's build the best design tools for organizers globally!
