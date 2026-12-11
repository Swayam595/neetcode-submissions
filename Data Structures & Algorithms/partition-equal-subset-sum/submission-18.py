class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if not self.__isPossible(nums):
            return False

        # return self.__recursive(0, nums, 0, sum(nums) // 2)
        # return self.__top_down(nums)
        # return self.__bottom_up(nums)
        return self.__bottom_up_optimised(nums)

    # TC - O(N)
    # SC - O(1)
    def __isPossible(self, nums) -> bool:
        N = len(nums)
        total_sum = sum(nums)
        if total_sum % 2 != 0:
            return False
        return True

    # TC -> O(N ^ 2)
    # SC -> O(M) 
    # N -> len of the nums
    # M -> total sum of nums list / 2
    def __bottom_up_optimised(self, nums: List[int]) -> bool:
        N = len(nums)
        total = sum(nums)
        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True
    
        for i in range(N - 1, -1, -1):
            new_dp = [False] * (target + 1)
            new_dp[0] = True
            for j in range(1, target + 1):
                take = dp[j - nums[i]] if j - nums[i] >= 0 else False
                skip = dp[j]

                new_dp[j] = take or skip
            dp = new_dp
        
        return dp[target]


    # TC -> O(N ^ 2)
    # SC -> O(N * M) 
    # N -> len of the nums
    # M -> total sum of nums list / 2 
    def __bottom_up(self, nums: List[int]) -> bool:
        N = len(nums)
        total = sum(nums)
        target = total // 2
        dp = [[False] * (target + 1) for _ in range(N + 1)]

        for i in range(N - 1, -1, -1):
            dp[i][0] = True
            for j in range(1, target + 1):
                take = dp[i + 1][j - nums[i]] if j - nums[i] >= 0 else False
                skip = dp[i + 1][j]
                dp[i][j] = take or skip
        
        return dp[0][target]

    # TC -> O(N ^ 2)
    # SC -> O(N + N * M) 
    # N -> len of the nums
    # M -> total sum of nums list / 2 
    def __top_down(self, nums: List[int]) -> bool:
        N = len(nums)
        total = sum(nums)
        target = total // 2
        memo = [[None] * (target + 1) for _ in range(N + 1)]
        return self.__top_down_helper(0, nums, 0, target, memo)

    def __top_down_helper(self, i: int, nums: List[int], subset1_sum: int, target: int, memo: List[List[int]]) -> bool:
        if target == 0:
            return True
        
        if i == len(nums) or target < 0:
            return False
        
        if memo[i][target] != None:
            return memo[i][target]
        
        take = self.__top_down_helper(i + 1, nums, subset1_sum + nums[i], target - nums[i], memo)
        skip = self.__top_down_helper(i + 1, nums, subset1_sum, target, memo)

        memo[i][target] = take or skip

        return memo[i][target]
    
    # TC -> O(2 ^ N) (TLE)
    # SC -> O(N)
    # N -> len of the nums 
    def __recursive(self, i: int, nums: List[int], subset1_sum: int, target: int) -> bool:
        if target == 0:
            return True

        if i == len(nums) or target < 0:
            return  False
        
        take = self.__recursive(i + 1, nums, subset1_sum + nums[i], target - nums[i])
        skip = self.__recursive(i + 1, nums, subset1_sum, target)

        return take or skip
