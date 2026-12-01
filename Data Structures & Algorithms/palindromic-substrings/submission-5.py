class Solution:
    def countSubstrings(self, s: str) -> int:
        return self.__two_pointer(s)

    # TC -> O(N ^ 2)
    # SC -> O(1)
    # N -> len of input string
    def __two_pointer(self, s: str) -> int:
        count = 0

        for i in range(len(s)):
            count += self.__calculate_palindromes(i, i, s)
            count += self.__calculate_palindromes(i, i + 1, s)

        return count
    
    def __calculate_palindromes(self, l: int, r: int, s: str) -> int:
        count = 0

        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1
        return count