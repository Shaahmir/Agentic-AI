---
name: fleet-slide
description: House style for Voltway Research recommendation decks. Use whenever a research recommendation or vehicle comparison needs to be turned into a PowerPoint.
---

# Voltway Research recommendation deck

## When to use

Use this skill when a briefing or comparison ends in a recommendation and someone asks for a slide or deck. The input is the finished recommendation text. Do not do any new research; work only from what you were given.

## Deck structure

The build_pptx tool always creates a cover slide first, then one slide for each item in the slides list. For this deck, pass exactly one content slide.

- Deck title (the `title` argument): "Fleet recommendation"
- One content slide holding the verdict and its supporting points

## Slide title

- Name the winner in five words or fewer, for example "Fleet pick: Tesla Model Y"
- Keep it under 35 characters so it fits on one line
- Use the vehicle's full name as it appears in the briefing, with no abbreviations or nicknames
- Do not use questions, hype words, or exclamation marks

## Key points

- Exactly three key points, in this order: cost, range, charging
- Each point is one line and under 12 words
- Use concrete numbers wherever the briefing has them, such as price in dollars, range in miles, and charge time in minutes
- Write numbers with units, for example "$44k", "330 mi range", "20 min to 80%"
- If the briefing has no number for a point, say so plainly, for example "Range not confirmed"
- Never invent or round up a figure that is not in the briefing

## Recommendation line

- The fourth and final bullet is one plain sentence
- It states the decision and names the runner-up, for example "Buy the Model Y; the Rivian EDV is the runner-up."
- No hedging words such as "might", "perhaps", or "could consider"

## Workflow

1. Read the briefing or comparison you were given
2. Pick the winner and the runner-up
3. Distill the three key points (cost, range, charging) from the briefing's own facts
4. Write the one-sentence recommendation
5. Call build_pptx once, with the deck title and a single slide whose bullets are the three key points followed by the recommendation sentence
6. Reply with the filename and a one-line summary of the verdict

## Example call

build_pptx(
    title="Fleet recommendation",
    slides=[{
        "title": "Fleet pick: Tesla Model Y",
        "bullets": [
            "From $44k, lowest of the three",
            "330 mi range covers daily routes",
            "20 min to 80% on fast chargers",
            "Buy the Model Y; the Rivian EDV is the runner-up."
        ]
    }]
)

## Common mistakes to avoid

- Calling build_pptx more than once, which overwrites the file
- Adding extra slides or a fourth key point
- Using figures from memory instead of the briefing
- Writing bullets longer than one line
- Naming the tool wrongly or trying to apply branding yourself; the tool handles the file, and you only supply the words