from collections import defaultdict, deque

class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        l = 0
        res = 0
        count = defaultdict(deque)

        for r in range(len(nums)):
            count[nums[r]].append(r)

            if len(count[nums[r]]) > k:
                l = max(l, count[nums[r]].popleft() + 1)

            res = max(res, r + 1 - l)

        return res