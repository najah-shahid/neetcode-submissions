from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.pointCounts = defaultdict(lambda: defaultdict(int))

    def add(self, point: List[int]) -> None:
        self.pointCounts[point[0]][point[1]] += 1
        
    def count(self, point: List[int]) -> int:
        res = 0
        x, y = point
        same_x = self.pointCounts.get(x,{})
        for y1, freq in same_x.items():
            dist = y1 - y
            if dist == 0:
                continue
            x2 = x + dist
            x3 = x - dist
            for x_i in (x2, x3):
                counts = self.pointCounts.get(x_i,{})
                res += freq * counts.get(y1, 0) * counts.get(y, 0)
        
        return res
            

        
