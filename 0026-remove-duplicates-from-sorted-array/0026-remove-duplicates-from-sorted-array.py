class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        point1=0
        point2=1
        result=1
        n=len(nums)
        while point2<n:
            if nums[point2]==nums[point2-1]:
                point2+=1
                continue
            else:
                nums[point1+1]=nums[point2]
                point1+=1
                point2+=1
                result+=1
        return result