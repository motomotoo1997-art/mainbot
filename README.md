# Human-like Viewer Chat Bot (Starter)

This repository provides a small, dependency-free starter project for building a chat bot that behaves like a human viewer. It focuses on message ingestion, lightweight analysis, short-term memory, and response selection you can later swap with an LLM or a more advanced classifier.

## Goals

- Observe live chat or replay comments.
- Analyze incoming messages for tone, topics, and questions.
- Respond like a human viewer (short, casual, contextual).
- Avoid spam and overly frequent replies.

## Project Layout

```
.
├── README.md
└── src
    ├── bot.py
    └── run.py
```

## How it Works

1. **Ingestion**: `run.py` reads chat lines from STDIN (you can wire it to a streaming API later).
2. **Analysis**: `bot.py` extracts signal (question, sentiment, topics, mentions).
3. **Memory**: a short rolling history keeps context for replies.
4. **Response**: a response policy picks a human-like, short reply or chooses to stay silent.

## Quick Start

```bash
python -m src.run
```

Type chat messages line by line. The bot will respond occasionally to mimic a human viewer.

## Run Script

If you prefer a helper script:

```bash
./run.sh
```

## Next Steps

- Replace the analyzer with a real NLP pipeline or LLM.
- Connect to a live chat provider (Twitch, YouTube, etc.).
- Add safety filters and allow/deny lists.
- Add timing jitter to emulate human typing.

## Safety & Etiquette

- Disclose bot usage when required by platform rules.
- Avoid impersonating specific individuals.
- Respect moderation policies and local laws.
