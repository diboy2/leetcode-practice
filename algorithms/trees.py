
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class BinaryTree:
     def __init__(self):
         self.root: Optional[TreeNode] = None


class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right

class BinarySearchTree:
     def __init__(self):
         self.root: Optional[TreeNode] = None

     def exists(self, val):
         node = self.root
         while node:
              if node.val == val: return True
              if node.val < val: node = node.right
              else: node = node.left
         return False

     def insert(self, val):
         """Insert a value into BST"""
         if not self.root:
             self.root = TreeNode(val)
             return
         node = self.root
         while node:
             if val < node.val:
                 if node.left:
                     node = node.left
                 else:
                     node.left = TreeNode(val)
                     return
             elif val > node.val:
                 if node.right:
                     node = node.right
                 else:
                     node.right = TreeNode(val)
                     return
             else:
                 return  # Value already exists


if __name__ == "__main__":
    from typing import Optional

    print("=== TreeNode Tests ===")
    node = TreeNode(5)
    assert node.val == 5
    assert node.left is None
    assert node.right is None
    print("TreeNode creation passed")

    left = TreeNode(3)
    right = TreeNode(7)
    root = TreeNode(5, left, right)
    assert root.left.val == 3
    assert root.right.val == 7
    print("TreeNode with children passed")

    print("\n=== BinarySearchTree Tests ===")
    bst = BinarySearchTree()

    # Test empty tree
    assert not bst.exists(5)
    print("Empty tree exists check passed")

    # Insert and find
    bst.insert(5)
    assert bst.exists(5)
    print("Insert and find root passed")

    bst.insert(3)
    bst.insert(7)
    bst.insert(1)
    bst.insert(9)
    #       5
    #     /   \
    #    3     7
    #   /       \
    #  1         9

    assert bst.exists(3)
    assert bst.exists(7)
    assert bst.exists(1)
    assert bst.exists(9)
    assert not bst.exists(2)
    assert not bst.exists(10)
    print("BST insert and exists passed")

    print("\nAll tests passed!")
