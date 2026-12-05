class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        cur_gas = 0
        start = 0
        i = 0
        while i<len(gas):
            cur_gas = cur_gas + gas[i] - cost[i]
            if cur_gas < 0:
                cur_gas = 0
                start = i+1
            i+=1
        return start

