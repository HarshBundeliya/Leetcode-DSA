class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(n)
        """
        n = len(nums)
        
        prefix = [nums[0]]
        for i in range(1,n):
            prefix.append(prefix[i-1] + nums[i])
            
        sufix = [prefix[n-1] - nums[0]]
        for i in range(1,n):
            sufix.append(sufix[i-1] - nums[i])

        diff = float("inf")
        result = -1
        for i in range(n):
            if n-1-i == 0:
                current_diff = abs((prefix[i]//(i+1)))
            else:
                current_diff = abs((prefix[i]//(i+1))-(sufix[i]//(n-1-i)))
            if current_diff < diff:
                diff = current_diff
                result = i
        return result