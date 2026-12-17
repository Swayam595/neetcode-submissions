class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # return self.__recursive(0, 0, m, n)
        # return self.__top_down(m, n)
        # return self.__bottom_up(m, n)
        return self.__bottom_up_optimised(m, n)

    # TC -> O(N * M)
    # SC -> O(N)
    def __bottom_up_optimised(self, m: int, n: int) -> int:
        dp = [0] * (n + 1)

        for r in range(m - 1, -1, -1):
            new_dp = [0] * (n + 1)
            for c in range(n - 1, -1, -1):
                if r == m - 1 and c == n - 1:
                    new_dp[c] = 1
                else:
                    new_dp[c] = dp[c] + new_dp[c + 1]
            dp = new_dp
        
        return dp[0]

    # TC -> O(N * M)
    # SC -> O(N * M)
    def __bottom_up(self, m: int, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if r == m - 1 and c == n - 1:
                    dp[r][c] = 1
                else:
                    dp[r][c] = dp[r + 1][c] + dp[r][c + 1]
        
        return dp[0][0]
    
    # TC -> O(N * M)
    # SC -> O(N * M)
    def __top_down(self, m: int, n: int) -> int:
        memo = [[0] * (n + 1) for _ in range(m + 1)]

        return self.__top_down_helper(0, 0, m, n, memo)
    
    def __top_down_helper(self, r: int, c: int, m: int, n: int, memo: List[List[int]]) -> int:
        if r == m - 1 and c == n - 1:
            return 1

        if r > m or c > n:
            return 0
        
        if memo[r][c] != 0:
            return memo[r][c]
        
        memo[r][c] = self.__top_down_helper(r + 1, c, m, n, memo) + self.__top_down_helper(r, c + 1, m, n, memo)
        return memo[r][c]
    
    # TC -> O(2 ^ (N * M)) (TLE)
    # SC -> O(N + M)
    def __recursive(self, r: int, c: int, m: int, n: int) -> int:
        if r == m - 1 and c == n - 1:
            return 1

        if r > m or c > n:
            return 0

        return self.__recursive(r + 1, c, m, n) + self.__recursive(r, c + 1, m, n)

