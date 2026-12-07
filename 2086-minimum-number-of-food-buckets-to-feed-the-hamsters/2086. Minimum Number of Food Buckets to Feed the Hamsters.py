class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        n = len(hamsters)
        count = 0
        for i in range(n):  
            if hamsters[i] == "." or hamsters[i] == "B":
                continue
            #check covered
            if i - 1 >= 0 and hamsters[i - 1] == "B":
                continue
            #check next pos
            if i + 1 < n and hamsters[i + 1] == ".":
                hamsters[i + 1] = "B"
                count += 1
                continue
            
            #check prev pos
            if i - 1 >= 0 and hamsters[i - 1] == ".":
                hamsters[i - 1] = "B"
                count += 1
                continue
            
            return -1
        
        return count
