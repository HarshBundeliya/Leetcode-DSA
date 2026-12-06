class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        """
        Time Complexity = O(nlogn)
        Space Complexity = O(n)
        """
        cars = [(target - position[i],speed[i]) for i in range(len(position))]
        cars.sort()

        stack = []

        for d, s in cars:
            current = d/s
            if stack and (current <= stack[-1]):
                pass
            else:
                stack.append(current)
        return len(stack)