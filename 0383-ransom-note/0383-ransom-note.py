class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        demand={}
        supply={}
        for i in range(len(ransomNote)):
            if ransomNote[i] in demand:
                demand[ransomNote[i]]+=1
            else:
                demand[ransomNote[i]]=1
        for i in range(len(magazine)):
            if magazine[i] in supply:
                supply[magazine[i]]+=1
            else:
                supply[magazine[i]]=1
        for char in demand:
            if char not in supply:
                return False
            if supply[char]<demand[char]:
                return False
        else:
            return True