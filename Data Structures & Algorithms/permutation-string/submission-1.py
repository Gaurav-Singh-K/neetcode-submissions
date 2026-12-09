class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        for i in range(len(s1)):
            freq[s1[i]] = freq.get(s1[i], 0)+1
        
        for i in range(len(s2)):
            if s2[i] in freq:
                f2 = {}
                if len(s1)+i <= len(s2):
                    for j in range(i, len(s1)+i):
                        f2[s2[j]] = f2.get(s2[j], 0)+1
                    if f2 == freq:
                        return True
        return False