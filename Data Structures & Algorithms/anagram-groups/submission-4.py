class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        results = defaultdict(list)

        for word in strs:
            freq = [0]*26
            for letter in word:
                index = ord('a') - ord(letter)
                freq[index] +=1 
            results[tuple(freq)].append(word)
        return list(results.values())
        