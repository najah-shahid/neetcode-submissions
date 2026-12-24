class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        n1 = len(num1)
        num1_int = 0
        for i in range(n1):
            num1_int = num1_int*10 + int(num1[i])

        n2 = len(num2)
        num2_int = 0
        for i in range(n2):
            num2_int = num2_int*10 + int(num2[i])
        
        ans = num1_int * num2_int
        if ans == 0:
            return "0"
        res_rev = ""
        while ans > 0:
            res_rev += str(ans % 10)
            ans = ans // 10

        return res_rev[::-1]

        


        
        