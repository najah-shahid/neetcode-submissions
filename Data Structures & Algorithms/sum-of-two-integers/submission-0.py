class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0
        for i in range(32):
            a_bit = (a >> i) & 1
            b_bit = (b >> i) & 1
            res_bit = a_bit ^ b_bit ^ carry
            carry = (a_bit & b_bit) | (carry & (a_bit | b_bit))
            if res_bit:
                res |= (1 << i)
        
        if res > 0x7FFFFFFF: # negative num
            res = ~(res ^ 0xFFFFFFFF)
        return res
        
 
            
        