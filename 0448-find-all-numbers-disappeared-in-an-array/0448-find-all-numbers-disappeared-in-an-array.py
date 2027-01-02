class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        nu=set(nums)
        res=[]
        for i in range(1,n+1):
            if i not in nu:
                res.append(i)
        return res

        