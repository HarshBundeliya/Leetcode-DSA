# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def validate(self, root, subRoot):
        maintree_queue = deque([root])
        subtree_queue = deque([subRoot])

        while subtree_queue:
            subtree_node = subtree_queue.popleft()
            if not maintree_queue:
                return False
            maintree_node = maintree_queue.popleft()

            if not subtree_node and not maintree_node:
                continue
            if not subtree_node or not maintree_node:
                return False

            if subtree_node.val != maintree_node.val:
                return False

            subtree_queue.append(subtree_node.left)
            subtree_queue.append(subtree_node.right)

            maintree_queue.append(maintree_node.left)
            maintree_queue.append(maintree_node.right)

        if maintree_queue:
            return False
        else:
            return True

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        """
        Time Complexity = O(n*k)
        Space Complexity = O(max(n, k))

        n = number of nodes in the main tree.
        k = number of nodes in subRoot.

        When comparing tree structures, you must preserve 
        positional relationships, not just traversal order.
        """
        queue = deque([root])

        while queue:
            node = queue.popleft()
            if self.validate(node, subRoot):
                return True
            
            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        return False