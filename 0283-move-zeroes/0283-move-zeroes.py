class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        p1=0
        p2=1
        while p2<n:
            if nums[p1]==0 and nums[p2]!=0:
                temp=nums[p1]
                nums[p1]=nums[p2]
                nums[p2]=temp
                p1+=1
                p2+=1
                continue
            elif nums[p1]==0 and nums[p2]==0:
                p2+=1
            elif nums[p1]!=0 and nums[p2]==0:
                p1+=1
            else:
                p1+=1
                p2+=1