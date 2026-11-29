# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.stack = []
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        """
        Time Complexity = O(h+k)
        Space Complexity = O(k)
        """
        if not root:
            return 
        node = root
        c = 0
        while True:
            while node:
                self.stack.append(node)
                node = node.left
            node = self.stack.pop()
            c += 1
            if k == c:
                return node.val
            node = node.right