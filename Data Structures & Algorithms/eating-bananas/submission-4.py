class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        m = max(piles)
        l = 1
        r = m
        while l <= r:
            mid = l + (r-l)//2
            c = 0
            for j in range(n):
                if piles[j]%mid == 0:
                    c += piles[j]//mid
                else:
                    c += piles[j]//mid + 1
            if c  <= h:
                r = mid -1
            else:
                l = mid +1

            
        return l
        