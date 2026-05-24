from pathlib import Path
import json


class LogWriter:
    def __init__(self, log_file: Path) -> None:
        self._log_file = log_file
        self._log_file.parent.mkdir(exist_ok=True)  # ディレクトリが存在しない場合は作成

    def save(self, entry: dict) -> None:
        """JSON形式でログを保存"""
        with open(self._log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")
