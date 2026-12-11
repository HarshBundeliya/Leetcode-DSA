class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)

        Distance to cycle entrance = Distance both pointers travel in Phase 2.
        """

        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        finder = nums[0]
        while finder != slow:
            finder = nums[finder]
            slow = nums[slow]

        return finder