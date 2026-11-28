class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-1,-1,0,1,2] = 0
        # #wehre the sum > 0, decrement right pointer by 1
        # -1 ; -1 , 7
        # #where the sum < 0 increment the left pointer  by 1 
        # -1,-1.5,2 != 0
        # #they are eual
        nums.sort()
        res = []
        for i in range(len(nums)):
            if nums[i] ==nums[i-1] and i > 0:
                continue

            curVal = nums[i]#-1

            l,r=  i+1,len(nums)-1 # 1,5

            while l<r:#1<5
                
               
                if curVal + nums[l] + nums[r] <0:#-1+0,-4
                    l+=1
                elif curVal + nums[l] + nums[r] > 0:
                    r-= 1
                else:
                    res.append([curVal,nums[l],nums[r]]) #-1,-1,-1,0,2
                    l+=1
                    while nums[l] == nums[l-1] and l<r:
                        l+=1
        return res
                    
        # final = []
        # for x,y,z in res:
        #     final.append([x,y,z])
        # return final

                

                


