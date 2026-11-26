class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest,values = 0, set(nums)

        for num in nums:
            sequence = num +1
            count = 1
            if num-1 not in values:
                while sequence in values:
                    sequence +=1
                    count += 1
            longest = max(longest,count)
        return longest
            
