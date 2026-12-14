from datetime import UTC, datetime


class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count


class Timestamp:
    def __call__(self):
        return datetime.now(UTC)


auto_increment = Counter()
timestamp = Timestamp()
