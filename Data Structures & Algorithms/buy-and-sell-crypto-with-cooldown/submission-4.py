class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # return self.__recursive(0, prices, True)
        # return self.__top_down(prices)
        return self.__bottom_up(prices)

    # TC -> O(N ^ 2)
    # SC -> O(N)
    # N -> len of the prices list
    def __bottom_up(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0, 0] for _ in range(n + 2)]

        for i in range(n - 1, -1, -1):
            for buying in [True, False]:
                j = 1 if buying else 0

                cooldown = dp[i + 1][j]
                if buying:
                    buy = dp[i + 1][0] - prices[i]
                    dp[i][j] = max(buy, cooldown)
                else:
                    sell = dp[i + 2][1] + prices[i]
                    dp[i][j] = max(sell, cooldown)
        
        return dp[0][1]


    # TC -> O(N ^ 2)
    # SC -> O(2N) ~ O(N)
    # N -> len of the prices list
    def __top_down(self, prices: List[int]) -> int:
        memo = [[None, None] for _ in range(len(prices) + 1)]

        return self.__top_down_helper(0, prices, True, memo)
    
    def __top_down_helper(self, i: int, prices: List[int], buying: bool, memo: List[List[bool]]) -> int:
        if i >= len(prices):
            return 0
        
        j = 1 if buying else 0

        if memo[i][j] != None:
            return memo[i][j]

        cooldown = self.__top_down_helper(i + 1, prices, buying, memo)
        if buying:
            buy = self.__top_down_helper(i + 1, prices, not buying, memo) - prices[i]
            memo[i][j] = max(buy, cooldown)
        else:
            sell = self.__top_down_helper(i + 2, prices, not buying, memo) + prices[i]
            memo[i][j] = max(sell, cooldown)
        
        return memo[i][j]
    
    # TC -> O(2 ^ N) (TLE)
    # SC -> O(N)
    # N -> len of the prices list
    def __recursive(self, i: int, prices: List[int], buying: bool) -> int:
        if i >= len(prices):
            return 0
        
        cooldown = self.__recursive(i + 1, prices, buying)

        if buying:
            buy = self.__recursive(i + 1, prices, not buying) - prices[i]
            return max(buy, cooldown)
        else:
            sell = self.__recursive(i + 2, prices, not buying) + prices[i]
            return max(sell, cooldown)