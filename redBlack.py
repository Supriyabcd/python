class Node:
    def __init__(self, key):
        self.key = key
        self.parent = None
        self.left = None
        self.right = None
        self.color = 1   
        #1 -> red, 0->black

class redBlackTree:
    def __init__(self):
        self.nil = Node(None)
        #Sentinel node
        self.root = self.nil

    def insert(self, key):
        new_node =  Node(key)
        parent = None
        current = self.root

        while current != self.nil:
            parent = current
            if new_node.key < current.key:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent
        if parent == self.nil:
            self.root = new_node
        elif new_node.key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        new_node.left = self.nil
        new_node.right = self.nil
        new_node.color = 1
        self.fix_insert(new_node)

    def fix_insert(self, node):
        while node.parent.color == 1: 
            #if parent is red 
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                if uncle.color == 1: 
                    #if uncle is red
                    node.parent.color = 0
                    uncle.color = 0
                    node.parent.parent.color = 1
                    node = node.parent.parent
                else:
                    #uncle->black, node->right child
                    if node == node.parent.right: 
                        node = node.parent
                        self.left_rotate(node)
                    #uncle->black, node->left child
                    node.parent.color = 0
                    node.parent.parent.color = 1
                self.left_rotate(node.parent.parent)
        self.root.color = 0 #root must be black

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.nil:
            y.left.parent = x

        y.parent = x.parent
        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else: 
            x.parent.left = y

        y.right = x
        x.parent = y

    def inorder_traversal(self, node):
        if node != self.nil:
            self.inorder_traversal(node.left)
            print(node.key, end=" ")
            self.inorder_traversal(node.right)

    def level_order_traversal(self):
        if self.root == self.nil:
            return
        
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            print(node.key, end=" ")
            if node.left != self.nil:
                queue.append(node.left)
            if node.right != self.nil:
                queue.append(node.right)

    def delete(self, key):
        self.delete_node(self.root, key)

    def delete_node(self, root, key):
        z = self.nil
        node = root

        while node != self.nil:
            if node.key == key:
                z = node 
            if node.key <= key:
                node = node.right
            else:
                node = node.left
        
        if z == self.nil:
            print("Key not found in the tree")
            return 
        
        y = z
        y_original_color = y.color
        if z.left == self.nil:
            x = z.right
            self.transplant(z, z.right)
        elif z.right == self.nil:
            x = z.left
            self.transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == 0:
            self.fix_delete(x)

    def fix_delete(self, node):
        while node != self.root and node.color == 0:
            if node == node.parent.left:
                sibling = node.parent.right
                if sibling.color == 1:
                    sibling.color = 0
                    node.parent.color = 1
                    self.left_rotate(node.parent)
                    sibling = node.parent.right
                if sibling.left.color == 0 and sibling.right.color == 0:
                    sibling.color = 1
                    node = node.parent
                else:
                    if sibling.right.color == 0:
                        sibling.left.color = 0
                        sibling.color = 1
                        self.right_rotate(sibling)
                        sibling = node.parent.right
                    sibling.color = node.parent.color
                    node.parent.color = 0
                    sibling.right.color = 0
                    self.left_rotate(node.parent)
                    node = self.root
            else:
                sibling = node.parent.left
                if sibling.color == 1:
                    sibling.color = 0
                    node.parent.color = 1
                    self.right_rotate(node.parent)
                    sibling = node.parent.left
                if sibling.right.color == 0 and sibling.left.color == 0:
                    sibling.color = 1
                    node = node.parent
                else:
                    if sibling.left.color == 0:
                        sibling.right.color = 0
                        sibling.color = 1
                        self.left_rotate(sibling)
                        sibling = node.parent.left
                        sibling.color = node.parent.color
                        node.parent.color = 0
                        sibling.left.color = 0

                        self.right_rotate(node.parent)
                        node = self.root

        node.color = 0
        

    def minimum(self, node):
        while node.left != self.nil:
            node = node.left
        return node
    
    def transplant(self, u, v):
        if u.parent == self.nil:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent
        

