---
version: 1
slug: "web-index-html"
primary_target: "web/index.html"
related_targets: []
---

# Chat screen (web/index.html)

Scope: the whole app, one screen. Mode: Operate. Audience: the owner alone, on a laptop, often in the evening; dark chosen by the owner. Task: paste link, load, ask, read answers. Constraint: as simple as possible, one column (owner chose "Satu kolom chat").

## Direction contract

THESIS: A single dark column where the video sits as one line above the conversation, like a "now playing" strip, and nothing else competes. Refuses the two-panel dashboard with an info rail and a big landing-page title.

OWN-WORLD: Near-black neutral ground (#0f0f0f family, YouTube dark), one lifted surface step for the composer, the strip and your own messages, YouTube red (#ff0033 family) only on the mark, the Send action and focus. System UI sans, two sizes for text, tabular numerals. Pill controls, 12px panels, no borders except the input edge.

STORY: The visitor pastes a link, sees the video appear as a strip (thumbnail, title, channel, subtitle language), asks, and reads the answer as plain text on the ground.

FIRST VIEWPORT: Top: 48px bar, red mark + name left. Empty state: centred column 720px; one line "Paste a YouTube link" heading, the link field with Load inside one pill, one hint line under it. After load: the strip replaces the field (with a "Change video" text action), three suggested questions sit under the strip until the first question is asked (the one shortcut for the most common job), the conversation fills the middle, the composer is pinned to the bottom of the viewport with Send in red.

FORM: Pinned by the owner (dark, red mark, single column), which beats the roll; concept-seed was deliberately not run. seed: none (direction pinned by owner)

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
