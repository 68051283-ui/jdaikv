class HashTable:
    def __init__(self, size: int = 1000):
        self.size = size
        self.table = [None] * size

    def hash(self, key: int) -> int:
        return hash(key) % self.size

    def set(self, key: int, value: int):
        # TODO(P4): Implement this function
        pass

    def get(self, key: int) -> int | None:
        # TODO(P4): Implement this function
        pass
