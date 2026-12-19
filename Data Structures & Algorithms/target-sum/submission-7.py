class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # return self.__recursive(0, nums, target, 0) # (TLE)
        return self.__top_down(nums, target)

    def __top_down(self, nums: List[int], target: int) -> int:
        total_sum = sum(nums)
        memo = [[None] * (2 * (total_sum + 1)) for _ in range(len(nums) + 1)]

        return self.__top_down_helper(0, nums, target, 0, memo)

    # TC -> O(N ^ 2)
    # SC -> O(2 * M) ~ O(M)
    # N -> len of nums list
    # M -> total sum of the nums list
    def __top_down_helper(self, i: int, nums: List[int], target: int, curr_sum: int, memo: List[List[int]]) -> int:
        if i == len(nums):
            return 1 if curr_sum == target else 0

        if memo[i][curr_sum] != None:
            return memo[i][curr_sum]
        
        add = self.__top_down_helper(i + 1, nums, target, curr_sum + nums[i], memo)
        subtract = self.__top_down_helper(i + 1, nums, target, curr_sum - nums[i], memo)

        memo[i][curr_sum] = add + subtract

        return memo[i][curr_sum]
    
    # TC -> O(2 ^ N)
    # SC -> O(N)
    def __recursive(self, i: int, nums: List[int], target: int, curr_sum: int) -> int:
        if i == len(nums):
            return 1 if curr_sum == target else 0
        
        add = self.__recursive(i + 1, nums, target, curr_sum + nums[i])
        subtract = self.__recursive(i + 1, nums, target, curr_sum - nums[i])

        return add + subtract