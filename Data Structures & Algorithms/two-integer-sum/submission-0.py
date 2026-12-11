class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        i = 0
        while i < len(nums):
            need = target - nums[i]
            if need in hashMap:
                return [hashMap[need], i]
            hashMap[nums[i]] = i
            i += 1
        