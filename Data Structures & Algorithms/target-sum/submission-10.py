class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # return self.__recursive(0, nums, target, 0) # (TLE)
        # return self.__top_down(nums, target)
        # return self.__bottom_up(nums, target)
        return self.__bottom_up_optimized(nums, target)

    # TC - O(N * M)
    # SC - O(M) where O(M) size of the memo array
    # N - Len(nums)
    # M - Total sum of the array
    def __bottom_up_optimized(self, nums: List[int], target: int) -> int:
        N = len(nums)
        total_sum = sum(nums)
        dp = dict()
        dp[0] = 1

        for i in range(N):
            next_dp = dict()
            for curr_sum, count in dp.items():
                add = curr_sum + nums[i]
                next_dp[add] = next_dp.get(add, 0) + count

                subtract = curr_sum - nums[i]
                next_dp[subtract] = next_dp.get(subtract, 0) + count
            dp = next_dp
        
        return dp.get(target, 0)



    # TC - O(N * M)
    # SC - O(N * M) where O(N * M) size of the memo array
    # N - Len(nums)
    # M - Total sum of the array
    def __bottom_up(self, nums: List[int], target: int) -> int:
        N = len(nums)
        total_sum = sum(nums)
        dp = [dict() for _ in range(N + 1)]
        dp[0][0] = 1

        for i in range(N):
            for curr_sum, count in dp[i].items():
                add = curr_sum + nums[i]
                dp[i + 1][add] = dp[i + 1].get(add, 0) + count
                
                subtract = curr_sum - nums[i]
                dp[i + 1][subtract] = dp[i + 1].get(subtract, 0) + count
        
        return dp[N].get(target, 0)

    # TC - O(N * M)
    # SC - O(N * M + N) where O(N * M) size of the memo array and O(N) is the recursion depth
    # N - Len(nums)
    # M - Total sum of the array
    def __top_down(self, nums: List[int], target: int) -> int:
        total_sum = sum(nums)
        memo = [[None] * (2 * (total_sum + 1)) for _ in range(len(nums) + 1)]

        return self.__top_down_helper(0, nums, target, 0, memo)

    def __top_down_helper(self, i: int, nums: List[int], target: int, curr_sum: int, memo: List[List[int]]) -> int:
        if i == len(nums):
            return 1 if curr_sum == target else 0

        if memo[i][curr_sum] != None:
            return memo[i][curr_sum]
        
        add = self.__top_down_helper(i + 1, nums, target, curr_sum + nums[i], memo)
        subtract = self.__top_down_helper(i + 1, nums, target, curr_sum - nums[i], memo)

        memo[i][curr_sum] = add + subtract

        return memo[i][curr_sum]
    
    # TC - O(2 ^ N)
    # SC - O(N) -> Max depth of the Recursion Tree 
    def __recursive(self, i: int, nums: List[int], target: int, curr_sum: int) -> int:
        if i == len(nums):
            return 1 if curr_sum == target else 0
        
        add = self.__recursive(i + 1, nums, target, curr_sum + nums[i])
        subtract = self.__recursive(i + 1, nums, target, curr_sum - nums[i])

        return add + subtract