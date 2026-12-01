# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def count(self, node, biggest):
        if not node:
            return 0
        good = 0
        if node.val>=biggest:
            good = 1
            biggest = node.val
        
        return good + self.count(node.left, biggest) + self.count(node.right, biggest)
        
    def goodNodes(self, root: TreeNode) -> int:
        """
        Time Complexity = O(n)
        Space Complexity = O(h)
        """
        return self.count(root, root.val)