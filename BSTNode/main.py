class BSTNode:
    def __init__(self, val=None):
        self.left = None
        self.right = None
        self.val = val

    def insert(self, val):
        if self.val is None:
            self.val = val
        elif self.val == val:
            return  # No duplicates allowed
        elif val < self.val and self.left is None:
            self.left = BSTNode(val)
        elif val < self.val and self.left is not None:
            self.left.insert(val)
        elif self.right is None:
            self.right = BSTNode(val)
        else:
            self.right.insert(val)

        
