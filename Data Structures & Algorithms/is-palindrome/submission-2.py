class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = s.lower()

        l,r = 0,len(word)-1

        while l<r:
            if word[l].isalnum() and word[r].isalnum():
                if word[l] == word[r]:
                    l+=1
                    r-=1
                else:
                    return False
            elif not word[l].isalnum():
                l+=1
            
            elif not word[r].isalnum():
                r-=1
            else:
                return False
        return True
            
            
            