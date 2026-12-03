class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # return self.__brute_force(nums)
        return self.__prefix_suffix_product(nums)

    def __prefix_suffix_product(self, nums: List[int]) -> int:
        n = len(nums)

        suffix_product = [1] * (n + 1)

        for i in range(n - 1, -1, -1):
            suffix_product[i] = nums[i] * suffix_product[i + 1]

        prefix_product = 0
        max_product = nums[0]

        for j in range(n):
            prefix_product = nums[j] * (prefix_product or 1)
            max_product = max(max_product, max(prefix_product, suffix_product[j]))
    
        return max_product
    
    # TC -> O(N ^ 2) --------- TLE
    # SC -> O(1)
    # N -> Len of nums array
    def __brute_force(self, nums: List[int]) -> int:
        max_product = -float('inf')
        n = len(nums)

        for i in range(n):
            curr_product = nums[i]
            max_product = max(max_product, curr_product)
            for j in range(i + 1, n):
                curr_product = curr_product * nums[j]
                max_product = max(max_product, curr_product)

        return max_product