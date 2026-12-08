class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash1={}
        hash2={}
        s1=sorted(s)
        t1=sorted(t)
        if len(s1)!=len(t1):
            return False
        for i in range(len(s1)):
            hash1[i]=s1[i]
        for i in range(len(t1)):
            hash2[i]=t1[i]
        for i in range(len(s1)):
            if hash1[i]!=hash2[i]:
                return False
        return True