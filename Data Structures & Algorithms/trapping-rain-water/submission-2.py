class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        lm = height[0]
        rm = height[r]
        ans = 0
        while(l <= r):
            if height[l] < height[r]:
                lm = max(lm, height[l])
                ans += lm - height[l]
                l += 1
            else:
                rm = max(rm, height[r])
                ans += rm - height[r]
                r -= 1
            

        return ans

