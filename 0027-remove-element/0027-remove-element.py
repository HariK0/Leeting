class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        l=0
        while val in nums:
            nums.remove(val)
        return len(nums)