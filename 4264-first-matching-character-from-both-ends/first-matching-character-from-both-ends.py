class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(1)
        """
        n = len(s)
        l = 0
        r = n-1
        while l<=r:
            if s[l] == s[r]:
                return l
            l += 1
            r -= 1
        return -1