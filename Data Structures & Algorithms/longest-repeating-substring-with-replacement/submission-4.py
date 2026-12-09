class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        ans = 0
        ma = 0
        i = 0
        j = 0
        freq = {}
        mf = 0
        while(j < n):
            freq[s[j]] = freq.get(s[j], 0)+1
            mf = max(mf, freq[s[j]])
            rep = (j-i+1)-mf
            if((j-i+1) - mf > k):
                freq[s[i]] -= 1 
                i += 1
            if rep <= k:
                ans = max(ans, j-i+1)
        
            j += 1
        return ans