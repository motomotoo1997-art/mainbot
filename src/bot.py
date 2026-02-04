from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from random import Random
from typing import Deque, Dict, Iterable, List, Optional
from collections import deque


POSITIVE_WORDS = {"cool", "nice", "great", "awesome", "love", "fun", "haha", "lol"}
NEGATIVE_WORDS = {"bad", "boring", "hate", "awful", "sad", "angry", "wtf"}
QUESTION_MARKERS = {"?", "почему", "как", "что", "когда", "где", "зачем", "who", "why", "how", "what"}
TOPIC_KEYWORDS = {
    "game": {"game", "игра", "level", "boss", "прохождение"},
    "tech": {"pc", "setup", "камер", "mic", "micro", "lag", "fps"},
    "meme": {"kek", "meme", "лол", "ржач", "топ"},
}


@dataclass
class Message:
    author: str
    text: str
    timestamp: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Analysis:
    is_question: bool
    sentiment: str
    topics: List[str]
    mentions_streamer: bool


class HumanLikeViewerBot:
    def __init__(
        self,
        display_name: str = "viewer_bot",
        max_history: int = 50,
        rng_seed: Optional[int] = None,
    ) -> None:
        self.display_name = display_name
        self.history: Deque[Message] = deque(maxlen=max_history)
        self.last_reply_at: Optional[datetime] = None
        self.rng = Random(rng_seed)
        self.user_last_message: Dict[str, datetime] = {}

    def ingest(self, messages: Iterable[Message]) -> List[str]:
        replies: List[str] = []
        for message in messages:
            self.history.append(message)
            self.user_last_message[message.author] = message.timestamp
            analysis = self.analyze(message)
            reply = self.maybe_reply(message, analysis)
            if reply:
                replies.append(reply)
        return replies

    def analyze(self, message: Message) -> Analysis:
        normalized = message.text.lower()
        tokens = set(normalized.split())

        is_question = "?" in normalized or any(marker in normalized for marker in QUESTION_MARKERS)
        positive = tokens.intersection(POSITIVE_WORDS)
        negative = tokens.intersection(NEGATIVE_WORDS)

        sentiment = "neutral"
        if positive and not negative:
            sentiment = "positive"
        elif negative and not positive:
            sentiment = "negative"
        elif positive and negative:
            sentiment = "mixed"

        topics = [topic for topic, keywords in TOPIC_KEYWORDS.items() if tokens.intersection(keywords)]
        mentions_streamer = "@stream" in normalized or "стример" in normalized

        return Analysis(
            is_question=is_question,
            sentiment=sentiment,
            topics=topics,
            mentions_streamer=mentions_streamer,
        )

    def maybe_reply(self, message: Message, analysis: Analysis) -> Optional[str]:
        if message.author == self.display_name:
            return None

        if self.last_reply_at and message.timestamp - self.last_reply_at < timedelta(seconds=12):
            return None

        if self.rng.random() < 0.55 and not analysis.is_question:
            return None

        response_options = self.build_responses(message, analysis)
        if not response_options:
            return None

        self.last_reply_at = message.timestamp
        return self.rng.choice(response_options)

    def build_responses(self, message: Message, analysis: Analysis) -> List[str]:
        responses: List[str] = []

        if analysis.is_question:
            responses.extend(
                [
                    "Хз, но звучит интересно 🤔",
                    "Мне кажется, да.",
                    "Не уверен, но вроде так.",
                    "О, хороший вопрос.",
                ]
            )
        if analysis.sentiment == "positive":
            responses.extend(
                [
                    "Дааа, топ!",
                    "Согласен, кайф.",
                    "Это прям отлично.",
                ]
            )
        if analysis.sentiment == "negative":
            responses.extend(
                [
                    "Печально, да.",
                    "Эх, бывает.",
                    "Надеюсь, дальше будет лучше.",
                ]
            )
        if analysis.mentions_streamer:
            responses.append("Стример сегодня в ударе!")

        if "game" in analysis.topics:
            responses.append("Этот момент прям жёсткий.")
        if "tech" in analysis.topics:
            responses.append("Сетап реально мощный.")
        if "meme" in analysis.topics:
            responses.append("Ахаха, в точку.")

        if not responses:
            responses.append(self.fallback_smalltalk(message))

        return responses

    def fallback_smalltalk(self, message: Message) -> str:
        options = [
            "Ого.",
            "Да-да.",
            "Лол.",
            "Хмм.",
        ]
        if len(message.text) > 60:
            options.append("Много текста, но звучит интересно.")
        return self.rng.choice(options)
