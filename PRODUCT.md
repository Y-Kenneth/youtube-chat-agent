# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

One person: the owner, a student living in China, on their own laptop. They have a YouTube link and want to know what the video says without watching all of it, in whatever language they ask in. (Confirmed: "hanya aku, di laptopku".)

## Product Purpose

YouTube Chat Agent lets you paste a YouTube link and chat with the video's transcript. It exists because Gemini, the one assistant that could read YouTube videos, is blocked where the owner lives. Success: paste, load, ask, and get a grounded answer in a few seconds, with no terminal.

## Positioning

The answers come from retrieval over the video's own subtitles (chunked, embedded, stored in ChromaDB, top chunks sent to the model), and the reply follows the language of the question, not the language of the video.

## Operating Context

Runs locally: `start.bat` launches `server.py` on 127.0.0.1:8000 and opens the browser. Needs a VPN for YouTube and Groq. Groq free-tier limits (about 8,000 tokens per minute) can interrupt rapid questions.

## Capabilities and Constraints

- Links: youtube.com/watch, youtu.be, /shorts/, /live/.
- Needs subtitles or auto captions in one of: en, id, zh, ja, ko, es, fr, de, pt, ar.
- One video at a time; loading a new one clears the previous transcript and conversation.
- Model: openai/gpt-oss-120b on Groq.
- Single-user stdlib server; not built for hosting.

## Brand Commitments

Name: YouTube Chat Agent. The mark is red, in the YouTube family (owner's request).

## Evidence on Hand

No screenshots, testimonials or usage data. Video titles and thumbnails come live from YouTube oEmbed and i.ytimg.com.

## Product Principles

- As simple as possible: one column, one job at a time (owner's request: "lebih simple lagi").
- Answers stay grounded in the transcript; say so when they cannot.
- No setup in the page; the page explains only what the visitor needs at that moment.
