class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)
        """
        n = len(nums)
        left = 0
        current_sum = 0
        result = float("inf")
        for right in range(n):
            current_sum = current_sum + nums[right]
            while current_sum >= target:
                result = min(result, right-left+1)
                current_sum = current_sum - nums[left]
                left += 1
        return 0 if result == float("inf") else result