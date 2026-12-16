class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        def isValid(triplet):
            return (triplet[0] <= target[0] and triplet[1] <= target[1] and triplet[2] <= target[2])
        
        tx,ty,tz = False, False, False
        for triplet in triplets:
            if isValid(triplet):
                if triplet[0] == target[0]:
                    tx = True
                if triplet[1] == target[1]:
                    ty = True
                if triplet[2] == target[2]:
                    tz = True
        return (tx and ty and tz)
        
