# Quickstart Guide

## Prerequisites
To use the Elastic Community Studio, you need an AI agent framework capable of reading the `agent/agent.md` and parsing our `schemas/`.

## Workflow
1. **Prepare Data:** Create a JSON file conforming to `schemas/event_schema.json`. See `examples/bangalore_meetup.json`.
2. **Select Template:** Identify the poster type you want to generate (e.g., `templates/announcement_poster.md`).
3. **Execute:** Feed both the JSON data and the selected template to the AI Agent.
4. **Output:** The agent will resolve all required skills and output a structured layout payload.
5. **Render:** Pass the output payload to your rendering engine of choice (Figma API, Canva integration, etc.).
