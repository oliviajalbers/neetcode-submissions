class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.heap = [0]
        for num in nums:
            if len(self.heap) < k + 1:
                self.push(num)
            elif num > self.top():
                self.pop()
                self.push(num)
        return self.top()

    def top(self):
        return self.heap[1]

    def push(self, val):
        self.heap.append(val)
        i = len(self.heap) - 1
        while i > 1:
            if self.heap[i] < self.heap[i // 2]:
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
            if 2 * i + 1 < len(self.heap) and self.heap[2 * i + 1] < self.heap[2 * i] and self.heap[2 * i + 1] < self.heap[i]:
                temp = self.heap[2 * i + 1]
                self.heap[2 * i + 1] = self.heap[i]
                self.heap[i] = temp
                i = 2 * i + 1
            elif self.heap[2 * i] < self.heap[i]:
                temp = self.heap[2 * i]
                self.heap[2 * i] = self.heap[i]
                self.heap[i] = temp
                i = 2 * i
            else:
                break
        return val
        