class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        y = abs(x)
        while y > 0:
            last_digit = y % 10
            res = res*10 + last_digit
            y = y // 10
        if x < 0:
            res *= -1
        if res > (1 << 31) - 1 or res < -(1 << 31):
            return 0
        return res
