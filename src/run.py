from __future__ import annotations

import sys
from datetime import datetime

from src.bot import HumanLikeViewerBot, Message


def main() -> None:
    bot = HumanLikeViewerBot(display_name="viewer_bot")
    print("Введите сообщения чата. Для выхода нажмите Ctrl+D.")

    for line in sys.stdin:
        text = line.strip()
        if not text:
            continue
        message = Message(author="viewer", text=text, timestamp=datetime.utcnow())
        replies = bot.ingest([message])
        for reply in replies:
            print(f"{bot.display_name}: {reply}")


if __name__ == "__main__":
    main()
