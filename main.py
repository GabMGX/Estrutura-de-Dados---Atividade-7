from hash_table import HashTable


hash_table: HashTable = HashTable()
hash_table.add("Cat", "Gato")
hash_table.add("Dog", "Cachorro")
hash_table.add("Bird", "Pássaro")

print(hash_table.get("Cat"))
print(hash_table.get("Dog"))
print(hash_table.get("Bird"))