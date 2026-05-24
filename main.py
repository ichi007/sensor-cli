from datetime import datetime, timezone, timedelta
from pathlib import Path

from sensors.keyboard import InputHandler
from counter import EventCounter
from storage.json_writer import LogWriter

JST = timezone(timedelta(hours=9))
LOG_FILE = Path("data/logs.json")


def main() -> None:
    handler = InputHandler()
    counter = EventCounter()
    writer = LogWriter(LOG_FILE)

    print("'a'+Enterでカウント、'q'+Enterで終了")
    while True:
        key = handler.wait_for_input()
        if key == "a":
            count = counter.increment()
            entry = {
                "timestamp": datetime.now(tz=JST).isoformat(),
                "event": "enter_pressed",
                "total_count": count,
            }
            writer.save(entry)
            print(f"aが{count}回押されました。")
        elif key == "q":
            print("終了します。")
            break


if __name__ == "__main__":
    main()
