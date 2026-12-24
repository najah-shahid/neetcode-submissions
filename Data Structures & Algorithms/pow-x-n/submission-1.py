class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x==0 or n == 0:
            return 1

        def myPowHelper(x, n):
            # n is a power of 2
            exp = 1
            res = x
            while exp < n:
                res = res*res
                exp *= 2
            return res
        
        powers = []
        abs_n = abs(n)
        for i in range(32):
            mask = 1 << i
            if (abs_n & mask):
                powers.append(mask)
        
        res = 1
        for power in powers:
            res *= myPowHelper(x, power)
        
        return res if n > 0 else 1/res 
            
        