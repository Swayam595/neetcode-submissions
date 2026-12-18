class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # return self.__recursive(0, amount, coins) # (TLE)
        # return self.__top_down(amount, coins)
        # return self.__bottom_up(amount, coins)
        return self.__bottom_up_optimised(amount, coins)

    # TC -> O(N * A)
    # SC -> O(A)
    # N -> len of the coins
    # A -> Amount
    def __bottom_up_optimised(self, amount: int, coins: List[int]) -> int:
        N = len(coins)
        dp = [0] * (amount + 1)

        for i in range(N - 1, -1, -1):
            new_dp = [0] * (amount + 1)
            for j in range(amount + 1):
                if j == 0:
                    new_dp[j] = 1
                else:
                    take = new_dp[j - coins[i]] if j - coins[i] >= 0 else 0
                    skip = dp[j]
                    new_dp[j] = take + skip
            dp = new_dp
        
        return dp[amount]

    # TC -> O(N * A)
    # SC -> O(N * A)
    # N -> len of the coins
    # A -> Amount
    def __bottomUp(self, amount: int, coins: List[int]) -> int:
        N = len(coins)
        M = amount

        dp = [[0] * (M + 1) for _ in range(N + 1)]

        for i in range(N - 1, -1, -1):
            for j in range(M + 1):
                if j == 0:
                    dp[i][j] = 1
                else:
                    take = dp[i][j - coins[i]] if j - coins[i] >= 0 else 0
                    skip = dp[i + 1][j]
                    dp[i][j] = take + skip
        
        return dp[0][M]

    # TC -> O(N * A)
    # SC -> O(N * A)
    # N -> len of the coins
    # A -> Amount
    def __top_down(self, amount: int, coins: List[int]) -> int:
        memo = [[-1] * (len(coins) + 1) for _ in range(amount + 1)]

        return self.__top_down_helper(0, amount, coins, memo)

    def __top_down_helper(self, i: int, amount: int, coins: List[int], memo: List[List[int]]) -> int:
        if i >= len(coins) or amount < 0:
            return 0
        
        if amount == 0:
            return 1
        
        if memo[amount][i] != -1:
            return memo[amount][i]
        
        take = self.__top_down_helper(i, amount - coins[i], coins, memo)
        skip = self.__top_down_helper(i + 1, amount, coins, memo)

        memo[amount][i] = take + skip
    
        return memo[amount][i]

    # TC -> O(2 ^ max(N, A / M))
    # SC -> O(N)
    # N -> len of the coins
    # A -> Amount
    # M -> smallest denomination
    def __recursive(self, i: int, amount: int, coins: List[int]) -> int:
        if i >= len(coins) or amount < 0:
            return 0
        
        if amount == 0:
            return 1
        
        take = self.__recursive(i, amount - coins[i], coins)
        skip = self.__recursive(i + 1, amount, coins)

        return take + skip