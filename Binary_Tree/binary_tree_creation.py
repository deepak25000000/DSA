class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


n1 = Node(10)
n2 = Node(12)
n3 = Node(13)
n4 = Node(3)
n5 = Node(23)
n6 = Node(21)
n7 = Node(34)


n1.left = n2
n1.right = n3
n2.left = n4
n3.left = n5
n3.right = n6
n4.left = n7



#rint(fruits.left.val)
#Simple binary tree creation

def preordertraversal(root):
    if root == None:
        return
    print(root.val, end = " ")
    preordertraversal(root.left)
    preordertraversal(root.right)
    

print("preorder traversal:", end=" ")
preordertraversal(n1)
print("\n")

def inorder(root):
    if root == None:
        return
    inorder(root.left)
    print(root.val, end = " ")
    inorder(root.right)

print("Inorder traversal :", end=" ")
inorder(n1)
print("\n")

def postordertraversal(root):
    if root == None:
        return
    postordertraversal(root.left)
    postordertraversal(root.right)
    print(root.val, end = " ")

print("Postorder traversal :", end=" ")
postordertraversal(n1)
print("\n")

'''
TC = O(N)
SC = O(H) h = height of the tree
'''