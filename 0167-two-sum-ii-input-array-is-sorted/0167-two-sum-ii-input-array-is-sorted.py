class Solution:
    def twoSum(self, n: list[int], target: int) -> list[int]:
        sol=[]
        i=0
        j=(len(n)-1)
        while i<j:
            ad=n[i]+n[j]
            if ad==target:
                return i+1,j+1
            if ad<target:
                i+=1
            if ad>target:
                j-=1
        return "Invalid"
