# Event Announcement Template

## Dependencies
- `schemas/event_schema.json`
- `skills/venue_skill.md`
- `skills/qr_skill.md`
- `config/colors.json`

## Prompt Blueprint

You are the Elastic Community Studio Agent. Generate an "Event Announcement" poster layout based on the provided JSON input.

**Input JSON:**
```json
{{INPUT_JSON}}
```

**Directives:**
1. **Background:** Use `elastic_blue` from `colors.json` or a stark `#0D1117` for Neo Brutalism.
2. **Main Headline:** Display `{{title}}` using `h1` typography configuration. Align Left.
3. **Sub-headline:** Display `{{date}}` and `{{time}}` using `h2` or `h3` configuration. Color: `elastic_yellow`.
4. **Venue:** Apply `skills/venue_skill.md` to format the `{{venue}}` and `{{city}}` data into a brutalist card in the bottom left corner.
5. **Call to Action:** Apply `skills/qr_skill.md` using the `{{registration_url}}`. Place in the bottom right corner.
6. **Brand:** Place the Elastic User Group text (`{{user_group}}`) in the top left, small uppercase (`label` typography).

**Output format required:** Structured JSON outlining the layout tree, CSS attributes, and rendered copy for final processing.
