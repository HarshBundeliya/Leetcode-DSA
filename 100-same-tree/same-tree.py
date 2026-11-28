# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        """
        Time Complexity = O(n)
        Space Complexity = O(w); where w is the maximum width of the tree. Worst case O(n).
        """
        pqueue = deque([p])
        qqueue = deque([q])

        while pqueue:
            pnode = pqueue.popleft()
            qnode = qqueue.popleft()
            if not pnode and not qnode:
                continue
            if not pnode or not qnode:
                return False
            if pnode.val != qnode.val:
                return False

            pqueue.append(pnode.left)
            pqueue.append(pnode.right)
            qqueue.append(qnode.left)
            qqueue.append(qnode.right)
        
        return True