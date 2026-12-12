class Solution:
    # TC - O(N + M)
    # SC - O(1)
    # N -> len of s
    # M -> len of t
    def isAnagram(self, s: str, t: str) -> bool:
        s_char_dict = self.__build_char_count(s)

        for char in t:
            if char not in s_char_dict:
                return False
            
            s_char_dict[char] -= 1
            if s_char_dict[char] == 0:
                del s_char_dict[char]
        
        return len(s_char_dict) == 0
        
    def __build_char_count(self, s: str) -> dict:
        char_dict = dict()

        for char in s:
            char_dict[char] = char_dict.get(char, 0) + 1

        return char_dict