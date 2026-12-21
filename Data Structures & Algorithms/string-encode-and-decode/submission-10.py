class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for word in strs:
            res += str(len(word)) +'#'+word
        return res

    def decode(self, s: str) -> List[str]:
        l,decoded_word = 0,[]

        while l<len(s):
            r=l
            while s[r]!='#':
                r+=1
            length = int(s[l:r])
            decoded_word.append(s[r+1:r+length+1])
            l = r+length+1
        return decoded_word
