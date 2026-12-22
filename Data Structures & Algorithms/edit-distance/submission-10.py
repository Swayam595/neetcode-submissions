class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # return self.__recursive(0, 0, word1, word2) #(TLE)
        # return self.__top_down(word1, word2)
        # return self.__bottom_up(word1, word2)
        return self.__bottom_up_optimised(word1, word2)

    # TC -> O(N * M)
    # SC -> O(M)
    # N -> len of word1
    # M -> len of word2
    def __bottom_up_optimised(self, s1: str, s2: str) -> int:
        N = len(s1)
        M = len(s2)

        dp = [0] * (M + 1)

        for i in range(N, -1, -1):
            new_dp = [0] * (M + 1)
            for j in range(M, -1, -1):
                if i == N:
                    new_dp[j] = M - j
                elif j == M:
                    new_dp[j] = N - i
                else:
                    if s1[i] == s2[j]:
                        new_dp[j] = dp[j + 1]
                    else:
                        insert = new_dp[j + 1]
                        delete = dp[j]
                        replace = dp[j + 1]

                        new_dp[j] = min(insert, delete, replace) + 1

            dp = new_dp

        return dp[0]

    # TC -> O(N * M)
    # SC -> O(N * M)
    # N -> len of word1
    # M -> len of word2
    def __bottom_up(self, s1: str, s2: str) -> int:
        N = len(s1)
        M = len(s2)

        dp = [[0] * (M + 1) for _ in range(N + 1)]

        for i in range(N, -1, -1):
            for j in range(M, -1, -1):
                if i == N:
                    dp[i][j] = M - j
                elif j == M:
                    dp[i][j] = N - i
                else:
                    if s1[i] == s2[j]:
                        dp[i][j] = dp[i + 1][j + 1]
                    else:
                        insert = dp[i][j + 1]
                        delete = dp[i + 1][j]
                        replace = dp[i + 1][j + 1]

                        dp[i][j] = min(insert, delete, replace) + 1
            
        return dp[0][0]

    # TC -> O(N * M)
    # SC -> O(N * M) [memo table] + O(N + M) [recursion depth] = O(N * M)
    # N -> len of word1
    # M -> len of word2
    def __top_down(self, s1: str, s2: str) -> int:
        memo = [[-1] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        return self.__top_down_helper(0, 0, s1, s2, memo)

    def __top_down_helper(self, i: int, j: int, s1: str, s2: str, memo: List[List[int]]) -> int:
        if i == len(s1):
            return len(s2) - j
        
        if j == len(s2):
            return len(s1) - i
        
        if memo[i][j] != -1:
            return memo[i][j]
        
        if s1[i] == s2[j]:
            memo[i][j] = self.__top_down_helper(i + 1, j + 1, s1, s2, memo)
        else:
            insert = self.__top_down_helper(i, j + 1, s1, s2, memo)
            delete = self.__top_down_helper(i + 1, j, s1, s2, memo)
            replace = self.__top_down_helper(i + 1, j + 1, s1, s2, memo)

            memo[i][j] = min(insert, delete, replace) + 1
        
        return memo[i][j]

    # TC -> O(3 ^ (N + M))
    # SC -> O(N + M)
    # N -> len of word1
    # M -> len of word2
    def __recursive(self, i: int, j: int, s1: str, s2: str) -> int:
        if i == len(s1):
            return len(s2) - j
        
        if j == len(s2):
            return len(s1) - i
        
        if s1[i] == s2[j]:
            return self.__recursive(i + 1, j + 1, s1, s2)

        insert = self.__recursive(i, j + 1, s1, s2)
        delete = self.__recursive(i + 1, j, s1, s2)
        replace = self.__recursive(i + 1, j + 1, s1, s2)

        return min(insert, delete, replace) + 1