class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        x=0
        c=0
        for i in nums:
            if i==1:
                c+=1
                x=max(x,c)
            elif i==0:
                c=0
        return x
            