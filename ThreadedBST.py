from collections import deque

class ThreadedBSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.is_threaded = False

class ThreadedBST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = ThreadedBSTNode(key)
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = ThreadedBSTNode(key)
                    current.left.right = current
                    #Make left's right point to current
                    current.left.is_threaded = True
                    return
                else:
                    current = current.left
            else:
                if current.right is None or not current.right.is_threaded:
                    new_node = ThreadedBSTNode(key)
                    new_node.right = current.right
                    current.right = new_node
                    new_node.is_threaded = True
                    return
                else:
                    current = current.right

    def inorder(self):
        current = self.root
        while current is not None:
            while current.left is not None:
                current = current.left
            print(current.key, end=" ")
            while current.is_threaded:
                current = current.right
                print(current.key, end=' ')
            current = current.right
        print()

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

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return True
            elif key <  current.key:
                current = current.left
            else:
                if current.is_threaded:
                    current = None
                else:
                    current = current.right
        return False
    
    def display_node_info(self, root):
        if root:
            self.display_node_info(root.left)
            print(f"Node: Key = {root.key}")
            print("Node is threaded") if self.root.is_threaded else print("Node is not threaded")
            self.display_node_info(root.right)

    def display_info(self):
        root = self.root
        self.display_node_info(root)

    
def main():
    tree = ThreadedBST()

    while True:
        print("\nMenu:")
        print("1. Insert")
        print("2. Search")
        print("3. In-order Traversal ")
        print("4. Display Node Information")
        print("5. Level order Traversal ")
        print("0. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            key = int(input("Enter key to insert: "))
            tree.insert(key)
            print(f"Inserted key {key}")
        elif choice == 2:
            key = int(input("Enter the key to search: "))
            if tree.search: print(f"{key} Found")
            else:  print(f"{key} not in the tree")
        elif choice == 3:
            print("In-order Traversal: ", end='')
            tree.inorder()
        elif choice == 4:
            print("Node information:")
            tree.display_info()
        elif choice == 5:
            print("Level Order Traversal: ", end='')
            tree.level_order()
        elif choice == 0:
            print("Exiting...")
            exit(0)
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


    