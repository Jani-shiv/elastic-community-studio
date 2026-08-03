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

## 🛠 Quick Start

Please read [docs/quickstart.md](./docs/quickstart.md) to understand how to load the Agent and execute skills.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests.

## 📝 License

This project is licensed under the Apache 2.0 License - see the [LICENSE](LICENSE) file for details.
