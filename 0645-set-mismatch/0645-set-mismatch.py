class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        d=-1
        m=-1
        for i in nums:
            k=abs(i)-1
            if nums[k]<0:
                d=abs(i)
            else:
                nums[k] *= -1
        for i, val in enumerate(nums):
            if val > 0:
                m = i + 1
                break
        return [d,m]