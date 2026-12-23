# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
Given the root of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.

The length of a path between two nodes is represented by the number of edges between them.
'''

class Solution:
    diameter = 0
    def solve(self, node):
        if node == None:
            return 0
        leftheight = self.solve(node.left)
        rightheight = self.solve(node.right)
        self.diameter = max(self.diameter, leftheight+rightheight)
        return 1 + max(leftheight, rightheight)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        self.solve(root)
        return self.diameter