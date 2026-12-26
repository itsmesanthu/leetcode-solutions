class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d=set()
        for i in bulbs:
            if i in d:
                d.remove(i)
            else:
                d.add(i)
        return list(sorted(d))
