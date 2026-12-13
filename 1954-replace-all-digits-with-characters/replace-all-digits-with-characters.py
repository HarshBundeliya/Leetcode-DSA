class Solution:
    def shift(self, c, num):
        return chr(ord(c) + num)
    def replaceDigits(self, s: str) -> str:
        """
        Time Complexity = O(n)
        Space Complexity = O(n)
        """
        n = len(s)
        result = []
        for i in range(n):
            if i & 1 == 1:
                result.append(self.shift(s[i-1],int(s[i])))
            else:
                result.append(s[i])
        return "".join(result)