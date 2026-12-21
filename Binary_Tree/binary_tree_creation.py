class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


fruits = Node("fruits")
banana = Node("banana")
apple = Node("apple")
mango = Node("mango")

fruits.left = banana
fruits.right = apple
apple.left = mango

print(fruits.left.val)
#Simple binary tree creation