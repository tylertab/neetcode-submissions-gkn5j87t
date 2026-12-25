class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:

        
        heap = [(y,x) for (x,y) in enumerate(nums)]


        heapq.heapify(heap)

        while len(heap) > 0 and k > 0:
            num, idx = heapq.heappop(heap)
            nums[idx] *= multiplier
            heapq.heappush(heap, (nums[idx], idx))
            k -= 1

            
        return nums

        

        
