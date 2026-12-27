from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_freqs = Counter(s1)
        s2_freqs = {}
        start = 0
        end = 0
        while end < len(s2):
            s2_freqs[s2[end]] = s2_freqs.get(s2[end], 0) + 1
            while start < len(s2) and s1_freqs.get(s2[end], 0) < s2_freqs.get(s2[end], 0):
                s2_freqs[s2[start]] -= 1
                start += 1

            if len(s1) == (end - start + 1):
                return True
            end += 1
        return False
            
        