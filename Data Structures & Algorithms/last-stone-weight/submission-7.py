class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.heap = [0]
        for stone in stones:
            self.push(stone)
        while len(self.heap) > 2:
            x = self.pop()
            y = self.pop()
            diff = abs(x - y)
            if diff > 0:
                self.push(diff)
        if len(self.heap) > 1:
            return self.heap[1]
        else:
            return 0


    def push(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1
        while (i // 2) >= 1:
            if self.heap[i] > self.heap[i // 2]:
                temp = self.heap[i // 2]
                self.heap[i // 2] = self.heap[i]
                self.heap[i] = temp
                i = i // 2
            else:
                break

    def pop(self) -> int:
        val = self.heap[1]
        self.heap[1] = self.heap[len(self.heap) - 1]
        self.heap.pop()
        i = 1
        while 2 * i < len(self.heap):
            if (2 * i + 1) < len(self.heap) and self.heap[2 * i + 1] > self.heap[2 * i] and self.heap[i] < self.heap[2 * i + 1]:
                temp = self.heap[2 * i + 1]
                self.heap[2 * i + 1] = self.heap[i]
                self.heap[i] = temp
                i = 2 * i + 1
            elif self.heap[i] < self.heap[2 * i]:
                temp = self.heap[2 * i]
                self.heap[2 * i] = self.heap[i]
                self.heap[i] = temp
                i = 2 * i
            else: 
                break
        return val

    
        