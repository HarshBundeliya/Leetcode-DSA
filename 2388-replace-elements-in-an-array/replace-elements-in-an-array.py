class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        """
        Time Complexity = O(n+m) ; Here, m is the number of operations.
        Space Complexity = O(n)

        This problem demonstrates how a hash map can provide O(1) 
        average-time lookups while maintaining an array's current state.
        """
        
        n = len(nums)
        num_to_index = {}
        for i in range(n):
            num_to_index[nums[i]] = i
        
        for old_num, new_num in operations:
            index = num_to_index[old_num]
            del num_to_index[old_num]
            nums[index] = new_num
            num_to_index[new_num] = index
        
        return nums