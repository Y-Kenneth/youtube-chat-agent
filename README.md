# Multilingual RAG-Based Video Transcript QA System

Paste a YouTube link, then chat with the video in your own language. It runs locally as a small web app called **YouTube Chat Agent**.

## Demo

[![YouTube Chat Agent: a link is pasted, the video loads, and questions in Indonesian and Chinese get answers in the same language](docs/screenshots/answer-chinese.png)](docs/demo.mp4)

**[Watch the 33-second demo video (MP4)](docs/demo.mp4)**: paste a link, ask in Indonesian, then in Chinese. The waits for indexing and for the model are shortened in the video.

| Start | Video loaded |
| --- | --- |
| ![Empty start screen with the YouTube link field](docs/screenshots/home.png) | ![The video shown as one strip with suggested questions](docs/screenshots/loaded.png) |

<p align="center"><img src="docs/screenshots/mobile.png" width="320" alt="The same conversation on a phone-width screen"></p>

## Why I Built This
I'm currently studying in China, and one of the most frustrating things here is that Google Gemini is blocked, even though i already changed my VPN server multiple times. Gemini was the only AI that could summarize and answer questions about YouTube videos directly. ChatGPT, Claude, and other AI tools simply can't access YouTube content. So instead of waiting for a solution, I decided to build my own — and use it as an opportunity to RAG and prompt engineering.

## What It Does
Basically you just need to paste any YouTube URL, and the agent fetches the transcript and lets you have a full conversation about the video. You can ask for summaries, key points, specific details, or anything else you're curious about. It automatically detects the video language and always responds in whatever language you ask in — so you can watch an Indonesian video and ask questions in English, Japanese, or Chinese and get answers in that language.

## How It Works
Instead of dumping the entire transcript into an AI model at once (which causes token limit errors on long videos), the agent uses a technique called RAG — Retrieval Augmented Generation. The transcript gets split into small overlapping chunks, each chunk gets converted into a vector (a list of numbers representing its meaning), and those vectors get stored in a local database called ChromaDB. When you ask a question, your question also gets converted into a vector, and the database finds the most semantically similar chunks. Only those relevant chunks get sent to the language model, which means the answers are more accurate and token usage stays low.

## Tech Stack
- Python 3.12.6
- Groq API (GPT-OSS 120B; Llama 3.3 70B was retired by Groq)
- ChromaDB
- Sentence Transformers
- youtube-transcript-api
- Web UI: Python's built-in `http.server` plus one plain HTML/CSS/JS page (`web/index.html`), no framework

## Setup
1. Clone the repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file with your Groq API key: `GROQ_API_KEY=your_key_here`
6. Run the web app: double-click `start.bat` (or `python server.py`). It opens http://127.0.0.1:8000 in your browser: paste a link, press **Load video**, then ask.
7. Prefer the terminal? `python agent.py` still works.
