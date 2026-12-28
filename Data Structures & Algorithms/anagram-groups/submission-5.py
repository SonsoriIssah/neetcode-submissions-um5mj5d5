class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = defaultdict(list)

        for word in strs:
            frequency = [0] * 26

            for letter in word:
                index = ord(letter) - ord('a')
                frequency[index] += 1
            
            anagrams[tuple(frequency)].append(word)
        
        return list(anagrams.values())