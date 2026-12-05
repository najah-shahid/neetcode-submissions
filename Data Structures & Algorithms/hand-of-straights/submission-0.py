from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        freqs = Counter(hand)
        for num in sorted(freqs):
            freq = freqs[num]
            if freq <= 0:
                continue
            for i in range(groupSize):
                next_freq = freqs[num + i]
                if next_freq < freq:
                    return False
                freqs[num + i] -= freq
        return True





        