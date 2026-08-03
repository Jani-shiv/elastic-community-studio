# Elastic Community Studio

![Elastic Community Studio](https://raw.githubusercontent.com/elastic/community-studio/main/assets/banners/main-banner.png)

> **The official AI-powered design automation framework for Elastic User Groups globally.**

Elastic Community Studio is a massive, highly-modular Design Operating System that turns structured meetup data into production-ready, brand-compliant posters. By leveraging our custom AI agents, strict JSON schemas, and predefined component skills, Community Studio eliminates repetitive design work for EUG organizers in cities like Gujarat, Chennai, Bangalore, Mumbai, Delhi, and beyond.

## 🌟 Mission

To empower community organizers to focus on what matters—building communities—by fully automating the creation of pixel-perfect, Elastic-branded design assets.

## 🚀 Key Features

*   **100% Brand Compliant**: Outputs strictly adhere to Elastic Brand Style, incorporating Neo Brutalism, Minimalism, and Glassmorphism.
*   **Prompt Architecture**: Advanced AI Prompt Engine driven by a centralized `agent.md` brain.
*   **Modular Skills**: Over 60+ reusable skills combining typography, layout, spacing, and output generation.
*   **Schema Validation**: Robust JSON schemas ensure input data is complete and accurate before generation.
*   **Accessibility First**: Built-in alt-text generation, WCAG-compliant color balance, and high readability standards.

## 📦 Supported Assets

The studio can generate 20+ different assets from a single event configuration:
*   Event Announcements & Countdowns
*   Registration Open & Milestones
*   Speaker & Venue Reveals
*   Workshops & Agenda
*   Community Polls & Quizzes
*   Thank You & Recap Cards
*   LinkedIn Carousels & Instagram Stories

## 🏗 Architecture

This is not a prompt collection. It is a complete AI Design Framework.

```text
elastic-community-studio/
├── agent/       # The "Brain" (Mission, rules, layout engine)
├── skills/      # Modular, reusable instructions for specific components
├── templates/   # Blueprint prompts orchestrating skills
├── config/      # Design rules (Typography, Spacing, Colors)
├── schemas/     # JSON schemas for data validation
└── docs/        # Complete framework documentation
```

## 🛠 How to Use (ChatGPT, Claude, & AI Agents)

Since this framework is a "Design Operating System", you don't just ask a generic question. You must load the framework into your AI of choice (like **ChatGPT**, **Claude**, **Claude Code**, or **Cursor**).

### Option 1: Using ChatGPT or Claude (Web UI)
1. **Load the Brain:** Copy the contents of `agent/agent.md` and paste it into the "Custom Instructions" or "System Prompt" of your AI.
2. **Provide the Brand Context:** Copy and paste the contents of `config/colors.json` and `config/typography.json` so the AI knows the exact brand hex codes.
3. **Pick a Template:** Open `prompts/sample_prompts.md` and copy the prompt for the poster you want (e.g., *Speaker Reveal*).
4. **Execute:** Paste the prompt into the chat, fill in your specific bracketed data (like `[SPEAKER_NAME]`), and hit send!

### Option 2: Using IDE Agents (Claude Code, Cursor, GitHub Copilot)
If you are using an IDE AI agent within this repository, you can simply point it to the framework directly!
```text
"Hey Claude, please read agent/agent.md and config/colors.json. Then, look at the Speaker Reveal prompt in prompts/sample_prompts.md. Generate a new SVG poster for John Doe, using this architecture."
```

For more detailed workflows, see [docs/quickstart.md](./docs/quickstart.md).

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests.

## 📝 License

This project is licensed under the Apache 2.0 License - see the [LICENSE](LICENSE) file for details.
