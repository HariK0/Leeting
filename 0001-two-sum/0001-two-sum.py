class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        fir=[]
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    fir=(i,j)
        return fir