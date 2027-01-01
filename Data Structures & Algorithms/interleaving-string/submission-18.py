class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # return self.__recursive(0, 0, 0, s1, s2, s3)    # (TLE)
        # return self.__top_down(s1, s2, s3)
        # return self.__bottom_up(s1, s2, s3)
        return self.__bottom_up_optimised(s1, s2, s3)

    # TC -> O(N * M) 
    # SC -> O(M)
    # N -> len of s1
    # M -> len of s2
    def __bottom_up_optimised(self, s1: str, s2: str, s3: str) -> bool:
        N = len(s1)
        M = len(s2)

        if N + M != len(s3):
            return False

        dp = [False] * (M + 1)
        dp[M] = True

        for i in range(N, -1, -1):
            new_dp = [False] * (M + 1)
            for j in range(M, -1, -1):
                if i == N and j == M:
                    new_dp[j] = True
                    continue
                
                res = False
                k = i + j

                if i < N and s1[i] == s3[k]:
                    res = dp[j]
                
                if not res and j < M and s2[j] == s3[k]:
                    res = new_dp[j + 1]
                    
                new_dp[j] = res
            dp = new_dp
        
        return dp[0]

    # TC -> O(N * M) 
    # SC -> O(N * M)
    # N -> len of s1
    # M -> len of s2
    def __bottom_up(self, s1: str, s2: str, s3: str) -> bool:
        N = len(s1)
        M = len(s2)

        if N + M != len(s3):
            return False

        dp = [[False] * (M + 1) for _ in range(N + 1)]
        dp[N][M] = True

        for i in range(N, -1, -1):
            for j in range(M, -1, -1):
                if i == N and j == M:
                    continue

                res = False
                k = i + j
                if i < N and s1[i] == s3[k]:
                    res = dp[i + 1][j]
                
                if not res and j < M and s2[j] == s3[k]:
                    res = dp[i][j + 1]

                dp[i][j] = res
        
        return dp[0][0]


    # TC -> O(N * M) 
    # SC -> O(N * M)
    # N -> len of s1
    # M -> len of s2
    def __top_down(self, s1: str, s2: str, s3: str) -> bool:
        memo = [[None] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        return self.__top_down_helper(0, 0, 0, s1, s2, s3, memo)

    def __top_down_helper(self, i: int, j: int, k: int, s1: str, s2: str, s3: str, memo: List[List[bool]]) -> bool:
        if k == len(s3):
            return i == len(s1) and j == len(s2)
        
        if memo[i][j] != None:
            return memo[i][j]

        res = False
        if i < len(s1) and s1[i] == s3[k]:
           res = self.__top_down_helper(i + 1, j, k + 1, s1, s2, s3, memo)
        
        if not res and j < len(s2) and s2[j] == s3[k]:
            res = self.__top_down_helper(i, j + 1, k + 1, s1, s2, s3, memo)

        memo[i][j] = res
        return memo[i][j]

    # TC -> O(2 ^ (N + M)) 
    # SC -> O(N + M)
    # N -> len of s1
    # M -> len of s2
    def __recursive(self, i: int, j: int, k: int, s1: str, s2: str, s3: str) -> bool:
        if k == len(s3):
            return i == len(s1) and j == len(s2)
        
        res = False
        if i < len(s1) and s1[i] == s3[k]:
            res = self.__recursive(i + 1, j, k + 1, s1, s2, s3)
        
        if not res and j < len(s2) and s2[j] == s3[k]:
            res = self.__recursive(i, j + 1, k + 1, s1, s2, s3)
        
        return res