from node import Node
import ctypes

class HashTable:
    def __init__(self, table_size: int = 5):
        self._table_size: int = table_size
        self._table: ctypes.Array = (ctypes.py_object * self._table_size)(*([None] * self._table_size))

    def _hash(self, key: str) -> int:
        return len(key) % self._table_size
    
    def add(self, key: str, value: str) -> None:
        index: int = self._hash(key)
        new_node: Node = Node(key, value)

        if not self._table[index]:
            self._table[index] = new_node
            return
        
        current: Node | None = self._table[index]
        while current:
            if current.key == key:
                current.value = value
                return
            if current.next is None:
                break
        if current:
            current.next = new_node
    
    def get(self, key: str) -> str | None:
        index: int = self._hash(key)
        current: Node | None = self._table[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None