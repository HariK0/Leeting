class Solution:
    def longestPalindrome(self, s: str) -> int:
        need={}
        summ=0
        t=False
        for i in range(len(s)):
            if s[i] in need:
                need[s[i]]+=1
            else:
                need[s[i]]=1
        for char in need:
            if need[char]%2 != 0:
                need[char]-=1
                summ+=need[char]
                t=True
            else:
                summ+=need[char]
        if t is True:        
            return summ+1
        else:
            return summ