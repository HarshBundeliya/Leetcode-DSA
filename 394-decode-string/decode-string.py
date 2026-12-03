class Solution:
    def decodeString(self, s: str) -> str:
        """
        Time Complexity = O(n + k)
        Space Complexity = O(n + k)

        n = length of the input string
        k = length of the decoded string
        """
        count_stack = []
        string_stack = []
        current_string = ""
        current_number = 0

        for c in s:
            if c.isdigit():
                current_number = current_number*10 + int(c)
            elif c == "[":
                string_stack.append(current_string)
                current_string = ""
                count_stack.append(current_number)
                current_number = 0
            elif c == "]":
                current_string = string_stack.pop() + (current_string * count_stack.pop())
            else:
                current_string += c

        return current_string