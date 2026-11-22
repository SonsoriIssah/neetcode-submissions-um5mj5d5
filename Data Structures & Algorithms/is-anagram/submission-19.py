class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        WordS = {}
        WordT  ={}


        for i in s:
            WordS[i] = WordS.get(i,0) + 1

        for j in t:
            WordT[j] = WordT.get(j,0) + 1

        return WordS == WordT

