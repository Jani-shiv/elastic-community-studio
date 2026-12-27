<div align="center">
  <img src="https://s206.q4cdn.com/471820867/files/design/site_logo/iAlZN6L-DJ-ONEMQIKAVRQ.png" alt="Elastic Logo" width="400">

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

**Magic Slash Commands! 🪄**
Once loaded, you can talk to ChatGPT normally, or use these instant shortcuts to trigger specific design workflows. **You can even combine them!** (e.g., `/linkedin /countdown`):

*   **📅 Event Lifecycle:** `/announcement`, `/countdown`, `/milestone`, `/recap`, `/thankyou`
*   **📱 Social Formatting:** `/linkedin`, `/twitter`, `/ig-post`, `/ig-story`, `/slack`, `/discord`
*   **👥 Components:** `/speaker`, `/agenda`, `/venue`, `/sponsor`, `/workshop`
*   **💡 Interactive:** `/poll`, `/quiz`, `/qna`, `/networking`
*   **🛠 Utility:** `/badge`, `/certificate`, `/seo`

### Method 2: Direct Local Generation (VS Code / CLI)
If you have a JSON file containing your event data (see `schemas/event_schema.json`), you can generate a **Neo-Brutalist SVG Poster** directly on your machine without an external renderer!

1. Prepare your event data matching the schema (e.g., `examples/ahmedabad_meetup.json`).
2. Run the included Python rendering engine:
   ```bash
   python scripts/render_svg.py examples/ahmedabad_meetup.json
   ```
   *(To use the dark glassmorphism style, run with `--style minimalist-dark`)*
3. The script will instantly output an SVG to the `output/` folder. Click on the `.svg` file in VS Code for an instant, infinitely scalable visual preview!

### Method 3: Using IDE Agents (Claude Code, Cursor)
If you are using an IDE AI agent, simply point it to the framework directly:
> *"Read `agent/agent.md` and `config/colors.json`. Look at the Speaker Reveal prompt in `prompts/sample_prompts.md`. Generate a new SVG poster for John Doe, using this architecture."*

---

## 🧩 How Skills Work & When To Use Them

This repository contains over **60+ modular skills** inside the `skills/` folder. These are not just generic prompts; they are isolated, laser-focused design instructions. 

The true power of the Elastic Community Studio is **Skill Combination**. The AI dynamically stitches these skills together based on the specific asset you request.

### Core Foundation (Used on EVERY generation)
No matter what you generate, the AI *always* runs these skills first to ensure brand compliance:
*   `color_system_skill.md` - Enforces pure Elastic Hex Codes and prevents forbidden color combinations.
*   `grid_alignment_skill.md` - Enforces the 12-column fluid grid and minimum 48px margins.
*   `visual_hierarchy_skill.md` - Ensures the viewer instantly knows what the event is about within 0.5 seconds.
*   `accessibility_skill.md` - Ensures high-contrast and generates alt-text for social media.

### Scenario: The "Speaker Reveal" Poster
If you ask the AI to generate a "Speaker Reveal" graphic, it dynamically combines:
1.  **`speaker_skill.md`**: Applies a high-contrast brutalist frame to the headshot.
2.  **`headline_skill.md`**: Enforces massive, bold typography for the speaker's name.
3.  **`color_system_skill.md`**: Colors the text `elastic_pink` to highlight the human element.

### Scenario: The "Registration Countdown"
If you are generating a "3 Days Left" reminder for Twitter, the AI chains:
1.  **`countdown_skill.md`**: Creates a massive, unmissable numerical layout (e.g., a giant "3").
2.  **`twitter_post_skill.md`**: Adjusts the layout spacing for a 16:9 Twitter aspect ratio.
3.  **`cta_skill.md`**: Adds an unmissable `elastic_yellow` "Register Now" button at the bottom.

### Scenario: The "Post-Event LinkedIn Carousel"
When generating a multi-slide carousel recap:
1.  **`linkedin_carousel_skill.md`**: Breaks the content into 1080x1080 swipeable squares with a progress indicator.
2.  **`recap_skill.md`**: Extracts the best quotes and metrics from your JSON data.
3.  **`copywriting_skill.md` & `hashtag_skill.md`**: Generates highly engaging, algorithm-friendly post text.

### Why is it built this way?
If Elastic updates their brand colors tomorrow, we don't need to rewrite 60 prompts. We simply update `config/colors.json`, and the entire ecosystem—from Speaker Cards to LinkedIn Carousels—instantly adapts!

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
