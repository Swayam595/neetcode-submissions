class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # return self.__recursive(0, 0, 0, s1, s2, s3)    # (TLE)
        return self.__top_down(s1, s2, s3)

    def __top_down(self, s1: str, s2: str, s3: str) -> bool:
        memo = [[None] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        return self.__top_down_helper(0, 0, 0, s1, s2, s3, memo)

    # TC -> O(K ^ 2) 
    # SC -> O(K)
    # K -> len of s3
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

    # TC -> O(2 ^ K) 
    # SC -> O(K)
    # K -> len of s3
    def __recursive(self, i: int, j: int, k: int, s1: str, s2: str, s3: str) -> bool:
        if k == len(s3):
            return i == len(s1) and j == len(s2)
        
        res = False
        if i < len(s1) and s1[i] == s3[k]:
            res = self.__recursive(i + 1, j, k + 1, s1, s2, s3)
        
        if not res and j < len(s2) and s2[j] == s3[k]:
            res = self.__recursive(i, j + 1, k + 1, s1, s2, s3)
        
        return res