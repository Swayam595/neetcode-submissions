import sys

sys.setrecursionlimit(10000)

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # min_coins = self.__recursive(0, coins, amount)
        # min_coins = self.__top_down(coins, amount)
        # min_coins = self.__bottom_up(coins, amount)
        min_coins = self.__bottom_up_optimised(coins, amount)

        return min_coins if min_coins != float('inf') else -1

    # TC -> O(A * N)
    # SC -> O(A)
    # A -> amount
    # N -> len of coins
    def __bottom_up_optimised(self, coins: List[int], amount: int) -> int:
        N = len(coins)
        M = amount

        dp = [float('inf')] * (M + 1)
        dp[0] = 0

        for i in range(N - 1, -1, -1):
            new_dp = [float('inf')] * (M + 1)
            for j in range(M + 1):
                if j == 0:
                    new_dp[j] = 0
                else:
                    take = float('inf')
                    if coins[i] <= j:
                        take = 1 + new_dp[j - coins[i]]
                    skip = dp[j]
                    new_dp[j] = min(take, skip)
            dp = new_dp
        return dp[M]

    # TC -> O(A * N)
    # SC -> O(A * N)
    # A -> amount
    # N -> len of coins
    def __bottom_up(self, coins: List[int], amount: int) -> int:
        N = len(coins)
        M = amount

        dp = [[float('inf')] * (M + 1) for _ in range(N + 1)]

        for i in range(N - 1, -1, -1):
            for j in range(M + 1):
                if j == 0:
                    dp[i][j] = 0
                else:
                    take = float('inf')
                    if coins[i] <= j:
                        take = 1 + dp[i][j - coins[i]]
                    skip = dp[i + 1][j]
                    dp[i][j] = min(take, skip)
        
        return dp[0][M]

    # TC -> O(A * N) TLE
    # SC -> O(A * N)
    # A -> amount
    # N -> len of coins
    def __top_down(self, coins: List[int], amount: int) -> int | float('inf'):
        memo = [[float('inf')] * (amount + 1) for _ in range(len(coins) + 1)]

        return self.__top_down_helper(0, coins, amount, memo)
    
    def __top_down_helper(self, i: int, coins: List[int], amount: int, memo: List[List[float]]) -> int | float:
        if amount == 0:
            return 0

        if i >= len(coins) or amount < 0:
            return float('inf')
        
        if memo[i][amount] != float('inf'):
            return memo[i][amount]
        
        take = float('inf')
        if coins[i] <= amount:
            take = 1 + self.__top_down_helper(i, coins, amount - coins[i], memo)
        skip = self.__top_down_helper(i + 1, coins, amount, memo)

        memo[i][amount] = min(take, skip)

        return memo[i][amount]
    
    # TC -> O(A * 2 ^ N) TLE
    # SC -> O(A)
    # A -> amount
    # N -> len of coins
    def __recursive(self, i: int, coins: List[int], amount: int) -> int | float('inf'):
        if amount == 0:
            return 0

        if i >= len(coins) or amount < 0:
            return float('inf')
        
        take = 1 + self.__recursive(i, coins, amount - coins[i])
        skip = self.__recursive(i + 1, coins, amount)

        return min(take, skip)