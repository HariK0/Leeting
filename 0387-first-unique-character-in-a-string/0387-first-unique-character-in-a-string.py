class Solution:
    def firstUniqChar(self, s: str) -> int:
        mapp={}
        for i in range(len(s)):
            if s[i] in mapp:
                mapp[s[i]]+=1
            else:
                mapp[s[i]]=1
        for i in range(len(s)):
            if mapp[s[i]]==1:
                return i
        else:
            return -1