
class Solution:
    def decodeString(self, s: str) -> str:
        """
        Time Complexity: O(n + k)
        Space Complexity: O(n + k)

        n = length of the input string
        k = length of the decoded string
        """
        counts = []
        texts = []
        current = ""
        number = 0

        for c in s:
            if c.isdigit():
                number = number * 10 + int(c)

            elif c == "[":
                counts.append(number)
                texts.append(current)
                number = 0
                current = ""

            elif c == "]":
                count = counts.pop()
                saved = texts.pop()
                current = saved + (current * count)

            else:
                current += c

        return current