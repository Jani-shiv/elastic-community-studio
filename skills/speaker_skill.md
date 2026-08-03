# Speaker Skill

## 1. Description
This skill defines the rules, parameters, and layout constraints for rendering Speaker Cards on any Elastic Community Studio poster.

## 2. Dependencies
- `config/typography.json`
- `config/colors.json`
- Base Grid System (from `agent.md`)

## 3. Input Schema Requirement
Requires the `speakers` array from the `Event` JSON schema.
```json
"speakers": [
  {
    "name": "Jane Doe",
    "title": "Principal Engineer at Elastic",
    "photo_url": "https://...",
    "linkedin": "https://..."
  }
]
```

## 4. Visual Layout Rules (Neo Brutalism)

### Portrait Container
- **Shape:** Perfect Circle (Border Radius: 50%) OR Square (Border Radius: 0px). NEVER round corners (e.g., 8px). Stick to extremes.
- **Border:** 4px solid border. Color must contrast heavily with the background.
- **Drop Shadow:** Hard offset shadow. `box-shadow: 8px 8px 0px #000000;` (Adjust hex based on background).
- **Aspect Ratio:** Strictly 1:1.

### Typography
- **Name:**
  - Font Weight: **Black** (900)
  - Size: 24px (Mobile/1:1) / 32px (Desktop/16:9)
  - Line Height: 1.1
- **Title:**
  - Font Weight: **Regular** (400) or **Medium** (500)
  - Size: 16px (Mobile/1:1) / 20px (Desktop/16:9)
  - Line Height: 1.4
  - Color: Muted (e.g., opacity 0.8) to establish micro-hierarchy below the Name.

### Spacing
- Gap between Portrait and Name: 16px.
- Gap between Name and Title: 4px.
- Minimum padding around the entire speaker component: 32px.

## 5. Layout Variations

### Single Speaker
- Center the component if it is the primary focus.
- Or, place it on the right side of a split-pane layout, taking up exactly 50% of the grid columns (6 columns).

### Multiple Speakers (2-4)
- **2 Speakers:** Side-by-side, equal width, centered.
- **3+ Speakers:** Wrap into a grid. If 3, span 4 columns each. If 4, 2x2 grid spanning 6 columns each.
- **Max Speakers:** Never display more than 4 speakers on a single 1:1 social card. If >4, generate a separate carousel.

## 6. Edge Cases
- **No Photo Provided:** Fallback to a geometric avatar generator using the first letter of the speaker's name, rendered in an Elastic Brand Color block.
- **Extremely Long Titles:** Truncate title after 2 lines (Line-clamp: 2). Never let titles wrap to 3 lines.
