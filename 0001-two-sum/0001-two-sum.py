class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mapp={}
        
        for i in range(len(nums)):
            mapp[nums[i]]=i
        for i in range(len(nums)):
            comp=target-nums[i]
            if comp in mapp and mapp[comp]!=i:
                st=[i,mapp[comp]]
                return st