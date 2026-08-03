# Elastic Community Studio - Sample Prompts

This document contains ready-to-use prompts for Community Organizers. You can copy and paste these prompts directly into the AI Design Agent (alongside your `agent.md` rules and `config/colors.json`) to instantly generate posters for any scenario.

> **Tip:** Replace the bracketed text like `[CITY]` or `[DATE]` with your specific meetup details.

---

## 1. Event Announcement
```text
Act as the Elastic Community Studio Agent. Generate an "Event Announcement" poster layout.
**Data:** 
- Title: Introduction to Vector Search
- Date: [DATE]
- Time: [TIME]
- Location: [VENUE], [CITY]
- Community: Elastic User Group [CITY]
**Design Rules:** Use the Announcement Skill. Background should be Light Gray (#F5F7FA). Headline in Elastic Navy (#0B1F3A). Include the Elastic Community Logo in the top left. CTA button should be Elastic Blue (#2563EB) reading "Register Now".
```

## 2. Registration Open
```text
Act as the Elastic Community Studio Agent. Generate a "Registration Open" graphic.
**Data:** 
- URL: [MEETUP_LINK]
- Title: [EVENT_TITLE]
**Design Rules:** Use the Registration Skill. Central focus must be a large QR code (using QR Skill). Background should be Pure White. Use Elastic Yellow (#FEC514) for the main CTA accent. Include the text "Scan to Register" in Dark Gray.
```

## 3. Registration Milestone
```text
Act as the Elastic Community Studio Agent. Generate a "Registration Milestone" graphic.
**Data:**
- Milestone: 100+ Attendees Registered!
- Event: [EVENT_TITLE]
**Design Rules:** Use the Milestone Skill. Background should be Elastic Teal (#00BFB3) with White text. The number "100+" must be massive (H1 scaling). Use Elastic Pink (#F04E98) as a subtle accent border.
```

## 4. Venue Reveal
```text
Act as the Elastic Community Studio Agent. Generate a "Venue Reveal" poster.
**Data:**
- Venue Name: [VENUE_NAME]
- Address: [ADDRESS]
- Partner: [PARTNER_COMPANY]
**Design Rules:** Use the Venue Skill. Place the partner logo in the bottom right. Use a Neo-Brutalist split layout (50% solid Elastic Navy, 50% Light Gray). Text should say "We are hosted by [PARTNER_COMPANY]".
```

## 5. Speaker Reveal
```text
Act as the Elastic Community Studio Agent. Generate a "Speaker Reveal" card.
**Data:**
- Speaker Name: [SPEAKER_NAME]
- Title: [SPEAKER_TITLE]
- Photo: [URL_TO_PHOTO]
**Design Rules:** Use the Speaker Skill. Render the speaker photo as a perfect circle with a 4px Elastic Navy border and hard 8px offset shadow. Name in Black (Weight: 900), Title in Dark Gray.
```

## 6. Countdown
```text
Act as the Elastic Community Studio Agent. Generate a "Countdown" graphic.
**Data:**
- Time Left: 3 Days To Go!
- Event: [EVENT_TITLE]
**Design Rules:** Use the Countdown Skill. Background must be Warning Orange (#F97316). Typography must be massive, centered, and Pure White. Add a harsh Black (#111827) drop shadow to the text.
```

## 7. Workshop Reminder
```text
Act as the Elastic Community Studio Agent. Generate a "Workshop Reminder".
**Data:**
- Topic: Hands-on with Kibana
- Requirement: Bring your laptop!
**Design Rules:** Use the Workshop Skill. Emphasize the "Bring your laptop" requirement with a badge (Badge Skill) in Elastic Yellow. Background should be Light Gray.
```

## 8. Agenda
```text
Act as the Elastic Community Studio Agent. Generate an "Agenda" layout.
**Data:**
- 18:00 - Doors Open
- 18:30 - Keynote
- 19:15 - Networking
**Design Rules:** Use the Agenda Skill. Format as a strict timeline list using Elastic Navy for the time blocks and Dark Gray for the descriptions. Divide sections with a 4px Medium Gray divider.
```

## 9. Community Poll
```text
Act as the Elastic Community Studio Agent. Generate a "Community Poll" graphic.
**Data:**
- Question: What should our next topic be?
- Options: A) Observability B) Search C) Security
**Design Rules:** Use the Poll Skill. Highlight the question in Elastic Pink (#F04E98). Render the options as distinct glassmorphism cards on a Light Gray background.
```

## 10. Quiz
```text
Act as the Elastic Community Studio Agent. Generate a "Quiz" graphic.
**Data:**
- Question: Which port does Elasticsearch run on by default?
**Design Rules:** Use the Quiz Skill. Large centered text in Elastic Navy. Add subtle abstract geometric shapes in Elastic Teal and Yellow in the background.
```

## 11. Networking
```text
Act as the Elastic Community Studio Agent. Generate a "Networking" graphic.
**Data:**
- Activity: Pizza & Networking
- Time: [TIME]
**Design Rules:** Use the Networking Skill. Vibrant and welcoming tone. Background should use a soft gradient of Teal to Blue (max 20% opacity). Main headline in Elastic Navy.
```

## 12. Thank You (General)
```text
Act as the Elastic Community Studio Agent. Generate a "Thank You" poster.
**Data:**
- Message: Thank you for attending!
**Design Rules:** Use the Thank You Skill. Use Success Green (#22C55E) as an accent. Minimalist layout with plenty of negative space.
```

## 13. Community Recap
```text
Act as the Elastic Community Studio Agent. Generate a "Community Recap" graphic.
**Data:**
- Attendees: 150+
- Pizzas Eaten: 40
- Swag Given: 100+
**Design Rules:** Use the Recap Skill. Format as a 3-column statistics grid. Numbers must be huge and in Elastic Pink (#F04E98).
```

## 14. Speaker Thank You
```text
Act as the Elastic Community Studio Agent. Generate a "Speaker Thank You" card.
**Data:**
- Speaker: [SPEAKER_NAME]
**Design Rules:** Re-use the Speaker Skill, but change the CTA/Header to read "Huge thanks to our speaker!". Use Elastic Teal for the accent colors.
```

## 15. Venue Thank You
```text
Act as the Elastic Community Studio Agent. Generate a "Venue Thank You" graphic.
**Data:**
- Partner: [PARTNER_NAME]
**Design Rules:** Place the partner logo front and center. "Hosted by [PARTNER_NAME]" in Elastic Navy.
```

## 16. Volunteer Thank You
```text
Act as the Elastic Community Studio Agent. Generate a "Volunteer Thank You" graphic.
**Data:**
- Names: [VOLUNTEER_1], [VOLUNTEER_2]
**Design Rules:** Minimalist list layout. Text "Our community runs on volunteers" in Elastic Pink.
```

## 17. Certificates
```text
Act as the Elastic Community Studio Agent. Generate a "Certificate of Participation".
**Data:**
- Attendee: [NAME]
- Event: [EVENT_TITLE]
**Design Rules:** Use the Certificates Skill. Must look highly professional. Pure White background, Elastic Navy borders. 
```

## 18. LinkedIn Carousel
```text
Act as the Elastic Community Studio Agent. Generate a 3-slide "LinkedIn Carousel".
**Data:**
- Slide 1: Event Title
- Slide 2: Speaker Bio
- Slide 3: Registration QR
**Design Rules:** Use the LinkedIn Carousel Skill. Ensure continuity between slides (e.g., a continuous graphical line). Aspect ratio exactly 1:1.
```

## 19. Instagram Story
```text
Act as the Elastic Community Studio Agent. Generate an "Instagram Story".
**Data:**
- Event: [EVENT_TITLE]
- CTA: Link in Bio!
**Design Rules:** Aspect ratio 9:16. Leave safe zones at the top (for IG UI) and bottom (for reply bar). Headline in the center. Background: Elastic Blue.
```

## 20. Banner
```text
Act as the Elastic Community Studio Agent. Generate a "Meetup Banner".
**Data:**
- Group: Elastic User Group [CITY]
**Design Rules:** Aspect ratio 16:9 or ultra-wide. High contrast. Elastic Logo on the left, Group name on the right. Dark Gray (#475569) background.
```
