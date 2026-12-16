class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def get_height(self, root):
        if not root:
            return 0
        return root.height

    def get_balance(self, root):
        if not root:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    def right_rotate(self, z):
        y = z.left
        T3 = y.right

        # Perform rotation
        y.right = z
        z.left = T3

        # Update heights
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def left_rotate(self, z):
        y = z.right
        T2 = y.left

        # Perform rotation
        y.left = z
        z.right = T2

        # Update heights
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, root, key):
        # 1. Standard BST insertion
        if not root:
            return Node(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root  # Ignore duplicate keys

        # 2. Update height of ancestor node
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        # 3. Get balance factor
        balance = self.get_balance(root)

        # 4. Check for imbalance and correct using the 4 cases
        # Left-Left (LL) Case
        if balance > 1 and key < root.left.key:
            print(f"Imbalance at node {root.key} (BF={balance}): Performing Right Rotation (LL)")
            return self.right_rotate(root)

        # Right-Right (RR) Case
        if balance < -1 and key > root.right.key:
            print(f"Imbalance at node {root.key} (BF={balance}): Performing Left Rotation (RR)")
            return self.left_rotate(root)

        # Left-Right (LR) Case
        if balance > 1 and key > root.left.key:
            print(f"Imbalance at node {root.key} (BF={balance}): Performing Left-Right Rotation (LR)")
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Right-Left (RL) Case
        if balance < -1 and key < root.right.key:
            print(f"Imbalance at node {root.key} (BF={balance}): Performing Right-Left Rotation (RL)")
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Pre-Order Traversal (Root -> Left -> Right) - tree structure
    def pre_order(self, root):
        if not root:
            return
        print(root.key, end=" ")
        self.pre_order(root.left)
        self.pre_order(root.right)

    # In-Order Traversal (Left -> Root -> Right) prints sorted values
    def in_order(self, root):
        if not root:
            return
        self.in_order(root.left)
        print(root.key, end=" ")
        self.in_order(root.right)


# --- Execution ---
if __name__ == "__main__":
    tree = AVLTree()
    root = None
    numbers = [30, 20, 40, 10, 5, 15, 25]

    for num in numbers:
        print(f"Inserting {num}...")
        root = tree.insert(root, num)

    print(f"\nRoot of balanced AVL tree: {root.key}")
    print("Pre-order traversal (shows structure):", end=" ")
    tree.pre_order(root)
    print("\nIn-order traversal (sorted order):", end=" ")
    tree.in_order(root)
    print()
