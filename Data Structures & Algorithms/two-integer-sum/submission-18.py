class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Values = {}

        for index, val in enumerate(nums):
            if target - val in Values:
                return [Values[target-val],index]
            Values[val] = index