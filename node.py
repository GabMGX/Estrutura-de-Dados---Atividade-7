class Node:
    def __init__(self, key: str, value: str):
        self._key: str = key
        self.value: str = value
        self.next: Node | None = None
    
    @property
    def key(self):
        return self._key