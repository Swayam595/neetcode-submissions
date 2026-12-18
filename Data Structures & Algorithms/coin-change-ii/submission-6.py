class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # return self.__recursive(0, amount, coins) # (TLE)
        return self.__top_down(amount, coins)

    # TC -> O(max(N, A / M) ^ 2)
    # SC -> O(N)
    # N -> len of the coins
    # A -> Amount
    # M -> smallest denomination
    def __top_down(self, amount: int, coins: List[int]) -> int:
        memo = [[-1] * (len(coins) + 1) for i in range(amount + 1)]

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