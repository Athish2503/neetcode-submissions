class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_most = {}

        for i in range(len(nums)):
            if nums[i] not in k_most:
                k_most[nums[i]] = 1
            else:
                k_most[nums[i]] +=1
        
        return [num for num,count in sorted(
            k_most.items(),
            key = lambda x: x[1],
            reverse = True
        )[:k]]
        
        