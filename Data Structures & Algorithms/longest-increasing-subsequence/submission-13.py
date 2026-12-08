class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # return self.__recursive(0, nums, -float('inf'), 0)
        # return self.__top_down(nums)
        # return self.__bottom_up(nums)
        return self.__bottom_up_optimised(nums)

    # TC -> O(N ^ 2)
    # SC -> O(N)
    # N -> Len of the nums list
    def __bottom_up_optimised(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            new_dp = [0] * (n + 1)
            for j in range(-1, i):
                take = 0
                if j == -1 or nums[j] < nums[i]:
                    take = 1 + dp[i + 1]
                skip = dp[j + 1]
                new_dp[j + 1] = max(take, skip)
            dp = new_dp
        
        return dp[0]

    
    # TC -> O(N ^ 2)
    # SC -> O(N ^ 2)
    # N -> Len of the nums list
    def __bottom_up(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(-1, i):
                take = 0
                if j == -1 or nums[j] < nums[i]:
                    take = 1 + dp[i + 1][i + 1]
                skip = dp[i + 1][j + 1]
                dp[i][j + 1] = max(take, skip)

        return dp[0][0]

    # TC -> O(N ^ 2)
    # SC -> O(N + N ^ 2) ~ O(N ^ 2)
    # N -> Len of the nums list
    def __top_down(self, nums: List[int]) -> int:
        cache = [[-1] * (len(nums) + 1) for _ in range(len(nums) + 1)]

        return self.__top_down_helper(0, -1, nums, cache)

    def __top_down_helper(self, i: int, j: int, nums: List[int], cache: List[int]) -> int:
        if i >= len(nums):
            return 0
        
        if cache[i][j + 1] != -1:
            return cache[i][j + 1]
        
        take = 0
        if j == -1 or nums[j] < nums[i]:
            take = 1 + self.__top_down_helper(i + 1, i, nums, cache)
        skip = self.__top_down_helper(i + 1, j, nums, cache)

        cache[i][j + 1] = max(take, skip)
        return cache[i][j + 1]
    
    # TC -> O(2 ^ N) (TLE)
    # SC -> O(N)
    # N -> Len of the nums list
    def __recursive(self, i: int, nums: List[int], last_num: int, curr_len: int) -> int:
        if i >= len(nums):
            return curr_len
        
        take = 0
        if last_num < nums[i]:
            take = self.__recursive(i + 1, nums, nums[i], curr_len + 1)
        
        skip = self.__recursive(i + 1, nums, last_num, curr_len)

        return max(take, skip)