# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def twoSumBSTs(self, root1: Optional[TreeNode], root2: Optional[TreeNode], target: int) -> bool:

        # trick of twoSum is we know target, so take num in root1 and search root2 for target - root1val

        q = deque()
        temp = root1
        q.append(temp)

        def checkMatch(node: Optional[TreeNode], val: int) -> bool:
            if not node:
                return False
            if node.val == val:
                return True
            elif node.val < val:
                return checkMatch(node.right, val)
            else:
                return checkMatch(node.left, val)


        while q:
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

            oneVal = node.val

            ret = checkMatch(root2, target - oneVal)
            if ret:
                return True

        return False
        