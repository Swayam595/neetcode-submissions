class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # return self.__brute_force(nums)
        # return self.__prefix_suffix_product(nums)
        # return self.__prefix_suffix_optimised(nums)
        return self.__kadanes_algorithm(nums)

    # TC -> O(N)
    # SC -> O(1)
    # N -> len of nums array
    def __kadanes_algorithm(self, nums: List[int]) -> int:
        max_product = -float('inf')
        curr_max = 1
        curr_min = 1

        for num in nums:
            temp = curr_max * num
            curr_max = max(curr_max * num, curr_min * num, num)
            curr_min = min(temp, num * curr_min, num)
            max_product = max(max_product, curr_max)
        
        return max_product

    # TC -> O(N)
    # SC -> O(1)
    # N -> len of nums array
    def __prefix_suffix_optimised(self, nums: List[int]) -> int:
        n = len(nums)
        max_product = -float('inf')

        suffix_prod = 0
        prefix_prod = 0

        for i in range(n):
            prefix_prod = nums[i] * (prefix_prod or 1)
            suffix_prod = nums[n - i - 1] * (suffix_prod or 1)

            max_product = max(max_product, max(prefix_prod, suffix_prod))

        return max_product

    # TC -> O(N)
    # SC -> O(N)
    # N -> len of nums array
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