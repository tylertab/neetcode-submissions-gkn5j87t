class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        
        #try each subarray
        #when checking each subarray we want hashset the count of items
        ans = [0]
        def dfs(i,count):
            if i >= len(nums):
                return
            count[nums[i]] = count.get(nums[i], 0) + 1
            ans[0] += (len(count) * len(count))

            dfs(i + 1, count)

            count[nums[i]] -= 1
            if count[nums[i]] == 0:
                del count[nums[i]]

        for i in range(len(nums)):
            dfs(i,dict())
        
        return ans[0]

