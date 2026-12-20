# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:

        # actually had this problem for an IBM interview, here's what I implemented below
        # oh wait this is NOT the same problem. This is range sum, NOT path sum

        # ok so if low, we stop recursing to the left. if high, stop going to the right
        # if current val > high or < low return 0

        # call both, if both return we add ourself
        # if only left returns, we add ourself if in range and return

        if not root:
            return 0

        left = self.rangeSumBST(root.left, low, high)
        right = self.rangeSumBST(root.right, low, high)

        if left and right:
            return root.val + left + right
        elif left:
            if root.val <= high:
                return root.val + left
            else:
                return left
        elif right:
            if root.val >= low:
                return root.val + right
            else:
                return right
        if root.val >= low and root.val <= high:
            return root.val
        return 0

        




        # below is path sum solution below - what I thought this question was asking
        '''

        if not root:
            return 0

        left = self.rangeSumBST(root.left, low, high)
        right = self.rangeSumBST(root.right, low, high)

        if left and right:
            return root.val + left + right
        elif left:
            if high < root.val: # is path finished?
                return left
            else: # else we must be part of path
                return root.val + left
        elif right:
            if low > root.val: # is path finished?
                return right
            else: # else we must be part of path
                return root.val + right
        elif root.val == low or root.val == high:
            return root.val
        return 0

        '''
        