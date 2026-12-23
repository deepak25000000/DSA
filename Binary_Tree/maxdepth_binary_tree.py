'''
Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3

'''
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, node):
        if node == None:
            return 0
        left_height = self.solve(node.left)
        right_height = self.solve(node.right)
        return 1 + max(left_height, right_height)
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.solve(root)

        