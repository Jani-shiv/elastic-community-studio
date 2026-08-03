<div align="center">
  <img src="https://raw.githubusercontent.com/elastic/community-studio/main/assets/banners/main-banner.png" alt="Elastic Community Studio" width="100%">

  # Elastic Community Studio 🎨
  
  **The official AI-powered design automation framework for Elastic User Groups globally.**
</div>

---

Elastic Community Studio is a massive, highly-modular **Design Operating System**. It turns unstructured or structured meetup data into production-ready, brand-compliant posters. By leveraging custom AI agents, strict JSON schemas, and predefined component skills, Community Studio eliminates repetitive design work for EUG organizers.

## 🌟 Mission
To empower community organizers to focus on what matters—building communities—by fully automating the creation of pixel-perfect, Elastic-branded design assets that rival the quality of Apple WWDC and Vercel.

---

## 🚀 How to Use (Read Carefully)

Because this is a Design Operating System, you must load the rules into your AI environment before asking it to generate designs.

### Method 1: Using ChatGPT (MANDATORY SETUP)
If you are using ChatGPT to generate copy, design prompts, or analyze meetup data, you **must** load the system instructions first. 

**MANDATORY STEP:**
1. Navigate to the `docs/` folder in this repository.
2. Open the file `docs/chatgpt_custom_instructions.txt`.
3. Copy the entire contents of this file.
4. Go to **ChatGPT > Explore GPTs > Create** (to make a Custom GPT) OR open a new chat.
5. Paste the contents as the **Custom Instructions / System Prompt**. 

This file acts as the "Brain" and injects the Elastic Color System, Typography Rules, and core Neo-Brutalist design constraints directly into ChatGPT.

### Method 2: Direct Local Generation (VS Code / CLI)
If you have a JSON file containing your event data (see `schemas/event_schema.json`), you can generate a **Neo-Brutalist SVG Poster** directly on your machine without an external renderer!

1. Prepare your event data matching the schema (e.g., `examples/bangalore_meetup.json`).
2. Run the included Python rendering engine:
   ```bash
   python scripts/render_svg.py examples/bangalore_meetup.json
   ```
   *(To use the dark glassmorphism style, run with `--style minimalist-dark`)*
3. The script will instantly output an SVG to the `output/` folder. Click on the `.svg` file in VS Code for an instant, infinitely scalable visual preview!

### Method 3: Using IDE Agents (Claude Code, Cursor)
If you are using an IDE AI agent, simply point it to the framework directly:
> *"Read `agent/agent.md` and `config/colors.json`. Look at the Speaker Reveal prompt in `prompts/sample_prompts.md`. Generate a new SVG poster for John Doe, using this architecture."*

---

## 🧩 How Skills Work & When To Use Them

This repository contains over **60+ modular skills** inside the `skills/` folder. These are not just prompts; they are isolated design instructions.

**How the AI uses them:**
The core agent automatically combines these skills based on what you are trying to generate. You don't need to manually read them all, but you should know they exist!

*   **When generating a speaker card:** The AI pulls from `skills/speaker_skill.md` (for photo framing) and `skills/color_system_skill.md` (for brand colors).
*   **When designing an agenda:** The AI pulls from `skills/schedule_skill.md` and `skills/grid_alignment_skill.md` to ensure perfect spacing.
*   **When writing LinkedIn copy:** The AI pulls from `skills/copywriting_skill.md` and `skills/hashtag_skill.md`.

Everything is modular. If the brand colors change, we only update `config/colors.json` and the entire ecosystem adapts.

---

## 🏗 Architecture

```text
elastic-community-studio/
├── agent/       # The "Brain" (Mission, rules, layout engine)
├── skills/      # 60+ modular, reusable instructions for specific components
├── templates/   # Blueprint prompts orchestrating skills
├── config/      # Design rules (Typography, Spacing, Colors)
├── schemas/     # JSON schemas for data validation
├── scripts/     # Local Python SVG renderers
└── docs/        # Complete framework documentation & ChatGPT prompts
```

## 🤝 Contributing
We welcome contributions! Please see `CONTRIBUTING.md` for details on our code of conduct, and the process for submitting pull requests.

## 📝 License
This project is licensed under the Apache 2.0 License.
