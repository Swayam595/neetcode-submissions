class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        if len(s) < len(t):
            return 0
        
        # return self.__recursive(0, 0, s, t)
        # return self.__top_down(s, t)
        # return self.__bottom_up(s, t)
        return self.__bottom_up_optimised(s, t)

    # TC -> O(N * M)
    # SC -> O(N)
    # M -> len of s
    # N -> len of t
    def __bottom_up_optimised(self, s: str, t: str) -> int:
        N = len(t)
        M = len(s)

        dp = [0] * (N + 1)

        for i in range(M, -1, -1):
            new_dp = [0] * (N + 1)
            for j in range(N, -1, -1):
                if j == N:
                    new_dp[j] = 1
                elif i == M:
                    continue
                else:
                    take = 0
                    if s[i] == t[j]:
                        take = dp[j + 1]
                    skip = dp[j]
                    new_dp[j] = take + skip
            dp = new_dp
        
        return dp[0]

    # TC -> O(N * M)
    # SC -> O(N * M)
    # M -> len of s
    # N -> len of t
    def __bottom_up(self, s: str, t: str) -> int:
        N = len(t)
        M = len(s)

        dp = [[0] * (N + 1) for _ in range(M + 1)]

        for i in range(M, -1, -1):
            for j in range(N, -1, -1):
                if j == N:
                    dp[i][j] = 1
                elif i == M:
                    continue
                else:
                    take = 0
                    if s[i] == t[j]:
                        take = dp[i + 1][j + 1]
                    skip = dp[i + 1][j]
                    dp[i][j] = take + skip

        return dp[0][0]

    # TC -> O(N * M)
    # SC -> O(N * M) (memo) + O(M) (recursove Stack) ~ O(N * M)
    # M -> len of s
    # N -> len of t
    def __top_down(self, s: str, t: str) -> int:
        memo = [[-1] * (len(t) + 1) for _ in range(len(s) + 1)]

        return self.__top_down_helper(0, 0, s, t, memo)

    def __top_down_helper(self, i: int, j: int, s: str, t: str, memo: List[List[int]]) -> int:
        if j == len(t):
            return 1
        
        if i == len(s):
            return 0
        
        if memo[i][j] != -1:
            return memo[i][j]

        take = 0
        if s[i] == t[j]:
            take = self.__top_down_helper(i + 1, j + 1, s, t, memo)

        skip = self.__top_down_helper(i + 1, j, s, t, memo)
        memo[i][j] = take + skip

        return memo[i][j]

    # TC -> O(2 ^ M)
    # SC -> O(M)
    # M -> len of s
    def __recursive(self, i: int, j: int, s: str, t: str) -> int:
        if j == len(t):
            return 1

        if i >= len(s):
            return 0

        take = 0
        if s[i] == t[j]:
            take = self.__recursive(i + 1, j + 1, s, t)

        skip = self.__recursive(i + 1, j, s, t)

        return take + skip
