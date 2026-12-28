class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = set(nums)
        maxSequence = 0 

        for val in lookup:
            curSequence = 1
            if val -1 not in lookup:
                start = val
                while start + 1 in lookup:
                    curSequence += 1
                    start +=1
            maxSequence = max(maxSequence,curSequence)
        return maxSequence
