class Solution:
    def resultingString(self, s: str) -> str:
        """
        Time Complexity = O(n)
        Space Complexity = O(n)
        """
        stack = []
        for i in range(len(s)):
            if stack and (abs(ord(s[i]) - ord(stack[-1]))) in (1,25):
                stack.pop()
            else:
                stack.append(s[i])
        return "".join(stack)