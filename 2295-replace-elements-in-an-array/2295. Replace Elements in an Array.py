class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        

        #nums to idx

        mpp = {num: i for i, num in enumerate(nums)}

        for x, y in operations:
            idx = mpp[x]
            nums[idx] = y
            mpp[y] = idx
        
        return nums