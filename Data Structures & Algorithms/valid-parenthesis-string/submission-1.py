class Solution:
    def checkValidString(self, s: str) -> bool:
        lefts = []
        stars = []
        for i in range(len(s)):
            if s[i] == '(':
                lefts.append(i)
            if s[i] == '*':
                stars.append(i)
            if s[i] == ')':
                if lefts:
                    lefts.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
        while lefts:
            left_idx = lefts.pop()
            if stars:
                star = stars.pop()
                if star < left_idx:
                    return False
            else:
                return False
                
        return True