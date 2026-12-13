class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.recentlyUsed = []
        
    def get(self, key: int) -> int:
        if key in self.cache:
            if key in self.recentlyUsed:
                self.recentlyUsed.remove(key)
            self.recentlyUsed.append(key)
            return self.cache[key]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value
        if key in self.recentlyUsed:
            self.recentlyUsed.remove(key)
        self.recentlyUsed.append(key)
        if len(self.cache) > self.capacity:
            del self.cache[self.recentlyUsed[0]]
            del self.recentlyUsed[0]
        


        
