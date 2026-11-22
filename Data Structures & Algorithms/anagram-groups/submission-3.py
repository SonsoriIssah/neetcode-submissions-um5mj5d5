class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            count = [0]*26
            for letter in word:
                index = ord(letter) - ord('a')
                count[index] += 1
            res[tuple(count)].append(word)
        
        return list(res.values())