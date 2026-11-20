---
name: YouTube Chat Agent
description: Paste a YouTube link and chat with the video's transcript, in one dark column.
colors:
  ground: "#0f0f0f"
  surface: "#212121"
  surface-2: "#2c2c2c"
  edge: "#3a3a3a"
  text: "#f1f1f1"
  muted: "#aaaaaa"
  placeholder: "#8f8f8f"
  red: "#ff0033"
  red-fill: "#d9002b"
  red-fill-hover: "#b80024"
  error: "#ff8a8a"
typography:
  headline:
    fontFamily: "Segoe UI Variable Text, Segoe UI, system-ui, -apple-system, Roboto, sans-serif"
    fontSize: "28px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Segoe UI Variable Text, Segoe UI, system-ui, -apple-system, Roboto, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.35
  body:
    fontFamily: "Segoe UI Variable Text, Segoe UI, system-ui, -apple-system, Roboto, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Segoe UI Variable Text, Segoe UI, system-ui, -apple-system, Roboto, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.55
  mono:
    fontFamily: "ui-monospace, Consolas, monospace"
    fontSize: "13px"
    fontWeight: 400
rounded:
  code: "4px"
  thumb: "8px"
  panel: "12px"
  bubble: "20px"
  composer: "26px"
  pill: "999px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "20px"
  lg: "24px"
components:
  button-light:
    backgroundColor: "{colors.text}"
    textColor: "{colors.ground}"
    typography: "{typography.title}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: "40px"
  button-send:
    backgroundColor: "{colors.red-fill}"
    textColor: "#ffffff"
    rounded: "{rounded.pill}"
    size: "40px"
  button-send-hover:
    backgroundColor: "{colors.red-fill-hover}"
  button-send-disabled:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.muted}"
  button-text:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    rounded: "{rounded.pill}"
    padding: "8px 10px"
  button-text-hover:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
  chip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    padding: "9px 16px"
  chip-hover:
    backgroundColor: "{colors.surface-2}"
  input-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.pill}"
    padding: "6px 6px 6px 20px"
  composer:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.composer}"
    padding: "6px 6px 6px 20px"
  bubble-you:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    rounded: "{rounded.bubble}"
    padding: "9px 16px"
  video-strip:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.panel}"
    padding: "10px"
---

# Design System: YouTube Chat Agent

## Overview

**Creative North Star: "Now Playing"**

One dark column, and the video sits at the top of it as a single strip, the way a player shows what is on. Everything below is the conversation: your questions as small lifted bubbles on the right, the answers as plain text straight on the ground, and a pill composer pinned to the bottom of the window. Nothing competes with that column: no side rail, no landing-page title once a video is loaded, no decoration.

The world borrows YouTube's own dark material: near-black ground, two quiet grey steps above it, rounded pill controls, and a red that is rationed. Red marks identity (the logo), intent (Send) and attention (focus ring, caret, selection), and nothing else. Depth is tonal, never shadowed. Type is the system UI sans at two text sizes, so the page reads as a tool the laptop already owns rather than a product with a voice of its own.

Density is calm rather than tight: 15px body at 1.55, 24px between messages, prose capped at 70ch inside a 720px column.

**Key Characteristics:**
- Single 720px column; the video is one strip, not a panel.
- Near-black ground with two tonal steps; no shadows.
- Red rationed to the mark, Send, focus, caret and selection.
- Pill geometry for every control; 12px for the one panel.
- System UI sans, 15px and 13px for text, 28px for the empty-state heading only.

## Colors

A neutral near-black stack in the YouTube dark family with a single, rationed red.

### Primary
- **Signal Red** (`red`): the mark's play-bubble, the 2px focus outline, the text caret, the focus-within edge of a pill (at 75% alpha) and text selection (at 35% alpha). Never a fill behind text.
- **Send Red** (`red-fill`): the filled Send button only. A deeper step of Signal Red so the white arrow on it holds about 5:1.
- **Send Red, lit** (`red-fill-hover`): Send's hover state.

### Neutral
- **Player Black** (`ground`): page ground, answer text background, and the composer's backing plate and fade.
- **Lifted Grey** (`surface`): the first step up. Video strip, link field and composer pills, suggestion chips, inline code.
- **Raised Grey** (`surface-2`): the second step. Your own message bubbles, hover states of chips and text buttons, thumbnail placeholder, disabled Send.
- **Rule Grey** (`edge`): table row rules and the scrollbar thumb. The only visible line colour.
- **Paper White** (`text`): body text, and the fill of the light Load button.
- **Caption Grey** (`muted`): hints, channel and subtitle meta, footer line, list markers, thinking state, text-button labels.
- **Placeholder Grey** (`placeholder`): input placeholders only.
- **Soft Error** (`error`): failed load and failed answer text. A pale red so it reads on near-black without competing with Signal Red.

### Named Rules
**The Rationed Red Rule.** Red appears on the mark, the Send action and focus/caret/selection. A new surface may not add a red fill, red text or red border anywhere else.

**The Two Steps Rule.** Elevation is expressed with `surface` and `surface-2` only. Your own words sit one step higher than the containers around them; the model's answer sits on the ground.

## Typography

**Body Font:** Segoe UI Variable Text (with Segoe UI, system-ui, -apple-system, Roboto, sans-serif)
**Mono Font:** ui-monospace (with Consolas, monospace), inline code only

**Character:** The machine's own UI face, set calmly. Weight 600 does all the emphasis work; there is no second family.

### Hierarchy
- **Headline** (600, 28px, 1.2, -0.01em; 24px under 560px): the single empty-state line, "Paste a YouTube link". Balanced wrapping. Does not appear once a video is loaded.
- **Title** (600, 15px): app name in the bar, the video title in the strip (1.35, clamped to two lines), answer sub-headings, table headers, button labels.
- **Body** (400, 15px, 1.55): questions, answers, chips, inputs. Answer prose capped at 70ch.
- **Label** (400, 13px): hint line, strip meta, footer note, tables on narrow screens.
- **Mono** (13px): inline code in answers, on a `surface` lozenge.

### Named Rules
**The Two Sizes Rule.** Running text uses 15px or 13px, nothing else. Answer headings stay at 15px and get weight, not size. The 28px headline is the only exception and lives only on the empty state.

**The Tabular Table Rule.** Tables in answers use tabular numerals.

## Layout

One centred column: 760px max with 20px side padding (720px of content), 14px padding under 560px. A 48px bar sits at the top with the mark and name on the left.

The empty state centres the headline, link pill and hint vertically in the window, lifted slightly above centre (12vh bottom padding). After load, the chat section fills the window height so the composer is at the bottom even before the first answer. The composer is sticky to the bottom of the viewport on a `ground` plate, with a 24px gradient fade above it so scrolled text dissolves rather than being cut through its letters.

Rhythm reuses 8px (gaps, small margins), 12px (paragraph and hint spacing), 20px (side padding, pill inset, headline gap) and 24px (between messages, fade height). Your bubbles are right-aligned at 80% max width (90% on mobile); answers are left-aligned and full column width.

Single breakpoint at 560px: the link pill stacks the field over a full-width 44px Load button and relaxes to a 20px radius, the thumbnail shrinks from 120px to 72px, and tables drop to 13px.

## Elevation & Depth

Flat. No `box-shadow` anywhere. Depth is tonal: `ground`, then `surface`, then `surface-2`. The one depth effect is the composer fade, a 24px linear gradient from transparent to `ground` above the sticky composer.

### Named Rules
**The No-Shadow Rule.** Lift is a lighter grey, never a shadow. Hover moves a control one tonal step up.

## Shapes

Everything interactive is a pill (999px), or a circle for the 40px Send button. The composer pill uses a 26px radius so it stays a rounded capsule when the textarea grows to multiple lines. The video strip is the only panel and uses 12px; its thumbnail uses 8px inside it. Your message bubbles use 20px. Inline code uses 4px.

Borders are absent. The pill carries a transparent 1px edge that turns Signal Red at 75% on focus-within; table rows use 1px `edge` rules. No other strokes.

## Components

### Buttons
- **Shape:** fully rounded pill (999px), 40px tall (44px stacked on mobile).
- **Light (Load video):** `text` fill with `ground` label, weight 600, 0 20px padding. Hover brightens to pure white.
- **Send:** 40px circle in Send Red with a white 18px stroke arrow. Hover to `red-fill-hover`; disabled drops to `surface-2` with a `muted` arrow.
- **Text button (Change video):** no fill, `muted` label, 8px 10px; hover gains a `surface-2` pill and `text` colour.
- **Inline retry:** underlined `text` link-style button after an error message.
- **Press:** buttons scale to 0.96 (Send 0.94) on active, 100ms. Disabled light buttons drop to 55% opacity.

### Chips
- **Style:** `surface` pill, no border, 9px 16px, body size.
- **State:** hover to `surface-2`. Suggestion chips are actions, shown under the strip until the first question, then hidden.

### Inputs / Fields
- **Style:** a `surface` pill holding a borderless field and its action button together (6px inset, 20px left).
- **Focus:** the pill's edge turns Signal Red at 75% via focus-within; the field itself has no outline. Placeholder in `placeholder` grey.
- **Composer:** same pill at 26px radius, bottom-aligned so Send stays at the foot as the textarea auto-grows to 180px.
- **Error:** status line below the field turns `error`.

### Navigation
A 48px bar: 28px red mark plus the name at weight 600. No links, no menu.

### Video Strip (signature)
The "now playing" line: a `surface` panel (12px radius, 10px padding) with a 120px 16:9 thumbnail (8px radius, links to YouTube, dims to 85% on hover), the title clamped to two lines, a `muted` 13px meta line (channel, subtitle language) and the Change video text button on the right.

### Messages
- **Yours:** right-aligned `surface-2` bubble, 20px radius, preserves line breaks.
- **Answers:** plain text on the ground, no container. Headings at 15px/600, lists with `muted` markers, tables with `edge` row rules and horizontal scroll. Thinking state is `muted` text breathing between 100% and 45% opacity over 1.4s.

### Motion
State transitions are 150ms (colour, border, opacity) and 100ms (press scale). All transitions and animations are removed under reduced motion.

## Do's and Don'ts

### Do:
- **Do** keep every screen to the single 720px column with the video as one strip at the top.
- **Do** express lift with `surface` then `surface-2`; put the model's answer straight on `ground`.
- **Do** use pills (999px) for controls and keep 12px for the one panel.
- **Do** keep running text at 15px or 13px and emphasise with weight 600.
- **Do** show focus with the 2px Signal Red outline at 2px offset, or the red focus-within edge on pills.

### Don't:
- **Don't** add red beyond the mark, Send, focus, caret and selection.
- **Don't** use box-shadows; depth here is tonal.
- **Don't** add borders other than the focus edge and table rules.
- **Don't** add a side rail or second panel next to the conversation.
- **Don't** wrap answers in cards or bubbles.
