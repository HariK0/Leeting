class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hash1={}
        store=[]
        for i in range(len(nums)):
            if nums[i] in hash1:
                hash1[nums[i]]+=1
            else:
                hash1[nums[i]]=1
        ls=sorted(hash1, key=hash1.get, reverse=True)
        for i in range(k):
            store.append(ls[i])
        return store