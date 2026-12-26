class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for index in range(len(nums)):
            for j in range((index + 1), len(nums)):
                if ((nums[index] + nums[j]) == target):
                    return [index, j]