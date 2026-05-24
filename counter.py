class EventCounter:
    def __init__(self) -> None:
        self._count: int = 0

    def increment(self) -> int:
        """カウントを1増やして現在値を返す"""
        self._count += 1
        return self._count

    def current(self) -> int:
        """現在のカウントを返す"""
        return self._count
