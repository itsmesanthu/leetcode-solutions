class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        res=[]
        n=len(nums)
        for i in range(n):
            count=0
            for j in range(n):
                if nums[j]<nums[i]:
                    count+=1
            res.append(count)
        return res