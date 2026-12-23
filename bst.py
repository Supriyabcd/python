from collections import deque

class TreeNode:
    def __init__(self, x):
        self.data = x
        self.left = None 
        self.right = None

class BST:
    def _init_(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if not node:
            return TreeNode(value)
        if value < node.data:
            node.left = self._insert(node.right, value)
            return node
        else: 
            node.right = self._insert(node.right, value)
        
    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value) :
        if not node:
            return False
        if node.data == value:
            return True
        if value < node.data:
            return self._search(node.left, value)
        else:
            return self._search(node.right, value)
    
    def inorderSuccessor(self, node):
        if node.right:
            return self._min_value_node(node.right)
        succ = None
        ancestor = self.root
        while ancestor != node:
            if node.data < ancestor.data:
                succ = ancestor
                ancestor = ancestor.left
            else : 
                ancestor = ancestor.right
        return succ

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current 
    
    def inorder_predecessor(self, node):
        if node.left:
            return self._max_value_node(node.left)
        pred = None
        ancestor = self.root
        while ancestor != node:
            if node.data > ancestor.data:
                pred = ancestor
                ancestor = ancestor.right
            else:
                ancestor = ancestor.left
        return pred
    
    def _max_vaue_node(self, node):
        current = node
        while current.right:
            current = current.right
        return current
    
    def delete_node(self, value):
        self.root = self._delete_node(self.root, value)

    def _delete_node(self, root, value):
        if not root:
            return root
        if value < root.data:
            root.left = self._delete_node(root.left, value)
        elif value > root.data:
            root.right = self._delete_node(root.right, value)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            temp = self._min_value_node(root.right)
            root.data = temp.data
            root.right = self._delete_node(root.right, temp.data)
            return root
        
    def level_order(self):
        result = []
        if not self.root:
            return result
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result
    
    def find_node(self, value):
        return self._find_node(self.root, value)
    
    def _find_node(self, root, value):
        if not root:
            return None
        if root.data == value:
            return root
        if value < root.data:
            return self._find_node(root.right)

def print_level_order(result):
    print(" ".join(map(str, result)))

def main():
    tree = BST()
    insert_sequence = [10, 5, 15, 3, 7, 12, 18, 1, 4, 6, 8, 11, 14, 17, 20]
    for value in insert_sequence:
        tree.insert(value)

    print_level_order(tree.level_order())

    search_seq = [100, 15, 19]
    for value in search_seq:
        print("Yes" if tree.search(value) else "No")

    node = tree.find_node(10)
    if node:
        succ = tree.inorderSuccessor(node)
        pred = tree.inorder_predecessor(node)
        print(f"Inorder successor of {node.data}: {succ.data if succ else 'None'}")
        print(f"Inorder predecessor of {node.data}: {pred.data if pred else 'None'}")

        delete_seq = [10, 15, 5, 7, 12]
        for value in delete_seq:
            tree.delete_node(value)

        print_level_order(tree.level_order())


if __name__ == "__main__":
    main()
    


        

    
