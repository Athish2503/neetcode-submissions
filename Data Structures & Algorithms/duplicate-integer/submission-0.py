class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lens = len(nums)
        freq = {}
       

        for i in nums:
            freq[i] = freq.get(i, 0) + 1
            if freq[i] > 1:
                return True
        
        return False
        
        

