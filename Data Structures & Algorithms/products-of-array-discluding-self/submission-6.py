class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]* len(nums)
        prePro = 1

        for i in range(len(nums)):
            res[i] *= prePro
            prePro *= nums[i]

        
        postPro = 1

        for i in range(len(nums)-1,-1,-1):
            res[i] *= postPro
            postPro *=nums[i]
        
        return res
            
