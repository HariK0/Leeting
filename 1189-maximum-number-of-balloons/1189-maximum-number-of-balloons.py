class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        need={}
        have={}
        for i in range(len(text)):
            if text[i] in have:
                have[text[i]]+=1
            else:
                have[text[i]]=1
        need= {'b':1,'a':1,'l':2,'o':2,'n':1}
        t=float('inf')
        for char in need:
            if char not in have:
                return 0
            else:
                count=have[char]//need[char]
                t=min(count,t)
        return t