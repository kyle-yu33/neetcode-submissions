class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math
        minK=max(piles)
        l, r = 1, max(piles)
        while l<=r:
            k=(l+r)//2 #k we test, mid
            t=0
            for p in piles:
                t+=math.ceil(p/k)         
            if t<=h:#should be <= , right?
                minK=min(minK,k)
                r=k-1
            else:
                l=k+1

        return minK