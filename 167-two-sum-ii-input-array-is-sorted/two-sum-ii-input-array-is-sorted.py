class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)
        """
        n = len(numbers)
        left = 0
        right = n-1
        
        while left < right:
            current_sum = numbers[left] + numbers[right]
            if current_sum == target:
                return [left+1, right+1]
            elif current_sum > target:
                right -= 1
            else:
                left += 1
        return []