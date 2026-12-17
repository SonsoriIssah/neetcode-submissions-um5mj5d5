class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        PreProduct = 1

        for i in range(len(nums)):
            res[i] = PreProduct
            PreProduct *= nums[i]
        
        PostProduct = 1

        for i in range(len(nums)-1,-1,-1):
            res[i] *= PostProduct
            PostProduct *= nums[i]
        
        return res
            
