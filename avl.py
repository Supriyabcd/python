from collections import deque

class AVLTree:
    class Node:
        def __init__(self, key):
            self.key = key
            self.left = None
            self.right = None
            self.height = 1

    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0 

    def balance_factor(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def update_height(self, node):
        if node:
            node.height = 1 + max(self.height(node.left), self.height(node.right))

    def right_rotate(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self.update_height(y)
        self.update_height(x)
        return x

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self.update_height(x)
        self.update_height(y)
        return y

    def balance(self, node):
        self.update_height(node)
        balance = self.balance_factor(node)
        if balance > 1:
            if self.balance_factor(node.left) < 0:
                node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1:
            if self.balance_factor(node.right) > 0:
                node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node

    def insert(self, node, key):
        if not node:
            return self.Node(key)
        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            return node
        return self.balance(node)

    def min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def delete_node(self, root, key):
        if not root:
            return root
        if key < root.key:
            root.left = self.delete_node(root.left, key)
        elif key > root.key:
            root.right = self.delete_node(root.right, key)
        else:
            if not root.left or not root.right:
                root = root.left if root.left else root.right
            else:
                temp = self.min_value_node(root.right)
                root.key = temp.key
                root.right = self.delete_node(root.right, temp.key)
            if not root:
                return root
            return self.balance(root)

    def in_order_traversal(self, root):
        if root:
            self.in_order_traversal(root.left)
            print(root.key, end=' ')
            self.in_order_traversal(root.right)

    def display_node_info(self, root):
        if root:
            self.display_node_info(root.left)
            print(f"Node: Key = {root.key}, Height = {root.height}, Balance Factor = {self.balance_factor(root)}")
            self.display_node_info(root.right)

    def insert_key(self, key):
        self.root = self.insert(self.root, key)

    def delete_key(self, key):
        self.root = self.delete_node(self.root, key)

    def in_order(self):
        self.in_order_traversal(self.root)
        print()

    def display_info(self):
        self.display_node_info(self.root)

    def level_order_traversal(self, root):
        if not root:
            return
        queue = deque([root])
        while queue:
            node = queue.popleft()
            print(node.key, end=' ')
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    def level_order(self):
        self.level_order_traversal(self.root)
        print()


if __name__ == "__main__":
    tree = AVLTree()

    while True:
        print("\nAVL Tree Operations:")
        print("1. Insert")
        print("2. Delete")
        print("3. In-order Traversal ")
        print("4. Display Node Information")
        print("5. Level order Traversal ")
        print("0. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            key = int(input("Enter key to insert: "))
            tree.insert_key(key)
            print(f"Inserted key {key}")
        elif choice == 2:
            key = int(input("Enter the key to delete: "))
            tree.delete_key(key)
            print(f"Deleted key {key}")
        elif choice == 3:
            print("In-order Traversal: ", end='')
            tree.in_order()
        elif choice == 4:
            print("Node information:")
            tree.display_info()
        elif choice == 5:
            print("Level Order Traversal:", end='')
            tree.level_order()
        elif choice == 0:
            print("Exiting...")
            exit(0)
        else:
            print("Invalid choice. Please try again.")
