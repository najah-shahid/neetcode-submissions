class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        max_idx = {}
        for i in range(len(s)):
            max_idx[s[i]] = i
        res = []
        i = 0
        while i < len(s):
            start = i
            size = max_idx[s[i]] - i + 1
            while i < start + size:
                size = max(size, max_idx[s[i]] - start + 1)
                i += 1
            res.append(size)

        return res