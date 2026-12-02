class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        res = sys.maxsize

        cur_sum = 0
        min_heap = [] #(prefix_sum, end_idx)

        for r in range(len(nums)):
            cur_sum += nums[r]
            if cur_sum >= k:
                res = min(res, r + 1)
            while min_heap and cur_sum - min_heap[0][0] >= k:
                prefix, end = heapq.heappop(min_heap)
                res = min(res, r - end)
            heapq.heappush(min_heap,(cur_sum, r))




        return -1 if res == sys.maxsize else res
    

