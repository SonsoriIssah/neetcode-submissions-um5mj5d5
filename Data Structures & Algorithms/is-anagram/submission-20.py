class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_s = {}
        word_t = {}

        for letter in s:
            word_s[letter] = word_s.get(letter,0)+1
        
        for letter in t:
            word_t[letter] = word_t.get(letter,0) +1

        return word_s == word_t