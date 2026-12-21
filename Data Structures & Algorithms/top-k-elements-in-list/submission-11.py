class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for i in range(len(nums)+1)]

        for num in nums:
            count[num] = count.get(num,0) +1
        
        for key,val in count.items():
            frequency[val].append(key)
        
        result = []

        for i in range(len(frequency)-1,-1,-1):
            for num in frequency[i]:
                result.append(num)
                if len(result) ==k:
                    return result
        