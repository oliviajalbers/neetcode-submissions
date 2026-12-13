class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.recentlyUsed = {}
        
    def get(self, key: int) -> int:
        if key in self.cache:
            if key in self.recentlyUsed:
                del self.recentlyUsed[key]
            self.recentlyUsed[key] = True
            return self.cache[key]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value
        if key in self.recentlyUsed:
            del self.recentlyUsed[key]
        self.recentlyUsed[key] = True
        if len(self.cache) > self.capacity:
            firstKey = next(iter(self.recentlyUsed))
            del self.cache[firstKey]
            del self.recentlyUsed[firstKey]
        


        
