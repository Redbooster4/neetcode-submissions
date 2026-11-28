class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = 0
        l = len(nums)
        for i in range(l):
            for j in range(i + 1, l):
                res = nums[i]+nums[j]
                if res == target:
                    return [i, j]
                else:
                    continue