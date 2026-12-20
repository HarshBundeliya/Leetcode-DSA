class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)
        """
        n = len(nums)
        left = 0
        right = 0
        current_sum = nums[0]
        result = float("inf")
        while left < n:
            if current_sum >= target:
                result = min(result, right-left+1)
                current_sum = current_sum - nums[left]
                left += 1
            else:
                right += 1
                if right < n:
                    current_sum = current_sum + nums[right]
                else:
                    break
        return 0 if result == float("inf") else result