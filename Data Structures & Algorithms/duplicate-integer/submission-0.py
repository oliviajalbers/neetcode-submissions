class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numCounts = {}
        for num in nums:
            if num in numCounts:
                return True
            else:
                numCounts[num] = 1
        return False
        