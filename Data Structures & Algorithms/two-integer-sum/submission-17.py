class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        values = {}

        for index,val in enumerate(nums):
            difference = target - val 
            if difference in values:
                return [values[difference], index]
            values[val] = index

