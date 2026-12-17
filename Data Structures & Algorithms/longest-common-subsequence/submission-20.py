class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        self.__N = len(text1)
        self.__M = len(text2)

        # return self.__recursive(0, 0, text1, text2)
        # return self.__top_down(text1, text2)
        # return self.__bottom_up(text1, text2)
        return self.__bottom_up_optimised(text1, text2)

    # TC -> O(N * M)
    # SC -> O(N)
    # N -> len of text1
    # M -> len of text2
    def __bottom_up_optimised(self, text1: str, text2: str) -> int:
        dp = [0] * (self.__N + 1)

        for j in range(self.__M - 1, -1, -1):
            new_dp = [0] * (self.__N + 1)
            for i in range(self.__N - 1, -1, -1):
                if text1[i] == text2[j]:
                    new_dp[i] = 1 + dp[i + 1]
                else:
                    new_dp[i] = max(
                        dp[i],
                        new_dp[i + 1]
                    )
            dp = new_dp
        
        return dp[0]
    
    # TC -> O(N * M)
    # SC -> O(N * M)
    # N -> len of text1
    # M -> len of text2
    def __bottom_up(self, text1: str, text2: str) -> int:
        dp = [[0] * (self.__N + 1) for _ in range(self.__M + 1)]

        for j in range(self.__M - 1, -1, -1):
            for i in range(self.__N - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[j][i] = 1 + dp[j + 1][i + 1]
                else:
                    dp[j][i] = max(dp[j + 1][i], dp[j][i + 1])
        
        return dp[0][0]


    # TC -> O(N * M)
    # SC -> O(N * M)
    # N -> len of text1
    # M -> len of text2
    def __top_down(self, text1: str, text2: str) -> int:
        memo = [[-1] * (self.__N + 1) for _ in range(self.__M + 1)]

        return self.__top_down_helper(0, 0, text1, text2, memo)
    
    def __top_down_helper(self, i: int, j: int, text1: str, text2: str, memo: List[List[int]]) -> int:
        if i >= self.__N or j >= self.__M:
            return 0
            
        if memo[j][i] != -1:
            return memo[j][i]
        
        if text1[i] == text2[j]:
            memo[j][i] = 1 + self.__top_down_helper(i + 1, j + 1, text1, text2, memo)
        else:
            take_char_at_i = self.__top_down_helper(i, j + 1, text1, text2, memo)
            take_char_at_j = self.__top_down_helper(i + 1, j, text1, text2, memo)

            memo[j][i] = max(take_char_at_i, take_char_at_j)
        
        return memo[j][i]

    # TC -> O(2 ^ ( N * M)) (TLE)
    # SC -> O(N + M)
    # N -> len of text1
    # M -> len of text2
    def __recursive(self, i: int, j: int, text1: str, text2: str) -> int:
        if i >= self.__N or j >= self.__M:
            return 0
        
        if text1[i] == text2[j]:
            return 1 + self.__recursive(i + 1, j + 1, text1, text2)

        take_char_at_i = self.__recursive(i, j + 1, text1, text2)
        take_char_at_j = self.__recursive(i + 1, j, text1, text2)

        return max(take_char_at_i, take_char_at_j)