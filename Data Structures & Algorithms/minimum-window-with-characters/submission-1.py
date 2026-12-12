
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        hm = {}

        for char in t:
            hm[char] = hm.get(char, 0) + 1

        missing = len(t)
        left = 0
        min_len = float("inf")
        start = 0

        for right in range(len(s)):

            if s[right] in hm:
                if hm[s[right]] > 0:
                    missing -= 1

                hm[s[right]] -= 1

            while missing == 0:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                if s[left] in hm:
                    hm[s[left]] += 1

                    if hm[s[left]] > 0:
                        missing += 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]
