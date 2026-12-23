class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        self.__DIRECTIONS = [[0 , 1], [0, -1], [1, 0], [-1, 0]]
        self.__N = len(matrix)
        self.__M = len(matrix[0])

        # return self.__longest_increasing_path_recursive(matrix)  # (TLE)
        return self.__top_down(matrix)

    # TC -> O(N * M) # (TLE)
    # SC -> O(N * M)
    # N -> # of rows in matrix
    # M -> # of cols in matrix
    def __top_down(self, matrix: List[List[int]]) -> int:
        memo = [[0] * (self.__M + 1) for _ in range(self.__N + 1)]
        longest_path = 0
        
        for r in range(self.__N):
            for c in range(self.__M):
                curr_path = self.__top_down_helper(r, c, matrix, -1, memo)
                longest_path = max(longest_path, curr_path)

        return longest_path
    
    def __top_down_helper(self, r: int, c: int, matrix: List[List[int]], prev: int, memo: List[List[int]]) -> int:
        if not self.__is_valid_pos(r, c, matrix, prev):
            return 0

        if memo[r][c] != 0:
            return memo[r][c]
        
        curr_longest_path = 0
        curr_num = matrix[r][c]
        matrix[r][c] = -1

        for r_offset, c_offset in self.__DIRECTIONS:
            r_new = r + r_offset
            c_new = c + c_offset

            curr_path = self.__top_down_helper(r_new, c_new, matrix, curr_num, memo)
            curr_longest_path = max(curr_longest_path, curr_path + 1)
        
        matrix[r][c] = curr_num
        memo[r][c] = curr_longest_path
        return memo[r][c]

    # TC -> O(N * M * 4 ^ (N * M)) # (TLE)
    # SC -> O(N * M)
    # N -> # of rows in matrix
    # M -> # of cols in matrix
    def __longest_increasing_path_recursive(self, matrix: List[List[int]]) -> int:
        longest_path = 0

        for i in range(self.__N):
            for j in range(self.__M):
                curr_path = self.__recursive(i, j, matrix, -1)
                longest_path = max(longest_path, curr_path) 
        
        return longest_path

    # TC -> O(4 ^ (N * M))
    # SC -> O(N * M)
    # N -> # of rows in matrix
    # M -> # of cols in matrix
    def __recursive(self, r: int, c: int, matrix: List[List[int]], prev: int) -> int:
        if not self.__is_valid_pos(r, c, matrix, prev):
            return 0
        
        curr_longest_path = 0
        curr_num = matrix[r][c]
        matrix[r][c] = -1

        for r_offset, c_offset in self.__DIRECTIONS:
            r_new = r + r_offset
            c_new = c + c_offset

            curr_path = self.__recursive(r_new, c_new, matrix, curr_num)
            curr_longest_path = max(curr_longest_path, curr_path + 1)
        
        matrix[r][c] = curr_num
        return curr_longest_path

    def __is_valid_pos(self, i: int, j: int, matrix: List[List[int]], prev: int) -> bool:
        return (
            0 <= i < self.__N and
            0 <= j < self.__M and
            matrix[i][j] != -1 and
            prev < matrix[i][j]
        )




