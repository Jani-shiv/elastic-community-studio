# Background Skill

## 1. Description
Applies deep dark or off-white backgrounds with optional subtle noise textures.

## 2. Dependencies
- `config/typography.json`
- `config/colors.json`
- Base Grid System (from `agent.md`)

## 3. Rules & Parameters
### Visual Styling (Neo Brutalism)
- **Borders:** 4px solid black/contrast.
- **Shadows:** Hard offset (8px x 8px) with no blur.
- **Colors:** Must use primary Elastic brand colors.

### Constraints
- Ensure a minimum of 32px padding from other elements.
- Always validate contrast ratio to maintain WCAG AAA compliance.

## 4. Edge Cases
- Handle missing data gracefully by collapsing the layout space (do not leave empty gaps).
- If text overflows, truncate or reduce font size dynamically based on the hierarchy rules.
