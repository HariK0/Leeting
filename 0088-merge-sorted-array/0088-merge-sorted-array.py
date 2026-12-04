class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        n1=nums1[:m]
        n2=nums2[:n]
        fi=sorted(n1+n2)
        nums1[:]=fi