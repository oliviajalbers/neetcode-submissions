class Pair:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class HashTable:
    DELETED = object()

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hashTable = {}
        for i in range(capacity):
            self.hashTable[i] = None

    def insert(self, key: int, value: int) -> None:
        hashValue = key % self.capacity
        firstDeleted = None
        while self.hashTable[hashValue] != None:
            if firstDeleted is None and self.hashTable[hashValue] is self.DELETED:
                firstDeleted = hashValue
            elif self.hashTable[hashValue].key == key:
                self.hashTable[hashValue].value = value
                return
            hashValue = (hashValue + 1) % self.capacity
        if firstDeleted is not None:
            self.hashTable[firstDeleted] = Pair(key, value)
        else:
            self.hashTable[hashValue] = Pair(key, value)
        self.size += 1
        if self.size >= (self.capacity / 2):
            self.resize()
        return

    def get(self, key: int) -> int:
        hashValue = key % self.capacity
        while self.hashTable[hashValue] != None:
            if self.hashTable[hashValue] is self.DELETED:
                hashValue = (hashValue + 1) % self.capacity
            elif self.hashTable[hashValue].key == key:
                return self.hashTable[hashValue].value
            else:
                hashValue = (hashValue + 1) % self.capacity
        return -1

    def remove(self, key: int) -> bool:
        hashValue = key % self.capacity
        while self.hashTable[hashValue] != None:
            if self.hashTable[hashValue] is not self.DELETED and self.hashTable[hashValue].key == key:
                self.hashTable[hashValue] = self.DELETED
                self.size -= 1
                return True  
            else:
                hashValue = (hashValue + 1) % self.capacity
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        oldCapacity = self.capacity
        self.capacity *= 2
        oldHashTable = self.hashTable
        self.hashTable = {}
        self.size = 0
        for i in range(self.capacity):
            self.hashTable[i] = None
        for i in range(oldCapacity):
            if oldHashTable[i] != None and oldHashTable[i] is not self.DELETED:
                self.insert(oldHashTable[i].key, oldHashTable[i].value)
        return




