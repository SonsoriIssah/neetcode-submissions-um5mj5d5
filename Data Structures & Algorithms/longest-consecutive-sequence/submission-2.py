class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        maxSequence = 0

        for val in values:
            start = val -1
            
            if start not in values:
                curSequence = 1
                sequence = val
                while sequence + 1 in values:
                    sequence +=1
                    curSequence +=1
                maxSequence = max(curSequence,maxSequence)
        return maxSequence
            
