class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)
        """
        best = float("-inf")
        sec_best = float("-inf")

        for num in nums:
            abs_num = abs(num)
            if abs_num > best:
                sec_best = best
                best = abs_num
            elif abs_num > sec_best:
                sec_best = abs_num
        
        return best * sec_best * (10**5)