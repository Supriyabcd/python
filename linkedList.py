class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class singlyLinkedList:
    def __init__(self):
        self.head = None

    def add_front(self,data):
        new_node = Node(data, self.head)    
        self.head = new_node

    def add_last(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def add_before(self, data, before):
        if not self.head:
            return
        if self.head.data == before:
            self.add_front(data)
            return
        prev, curr = None, self.head
        while curr and curr.data != before:
            prev, curr = curr, curr.next
        if curr:
            prev.next = Node(data,curr) 
        print( "Insertion done \n")

    def add_after(self, data, after):
        temp = self.head
        while temp and temp.data != after:
            temp = temp.next
        if temp:
            temp.next = Node(data, temp.next) 
        print("Insertion done \n")

    def delete_front(self):
        if self.head:
            self.head = self.head.next
        print("Deletion at front done")

    def delete_last(self):
        if not self.head:
            return
        if not self.head.next:
            del self.head
            self.head = None
            return
        temp = self.head
        while temp.next and temp.next.next:
            temp = temp.next
        temp.next = None
        print("Deletion at last done")

    def delete_before(self, before):
        if not self.head or not self.head.next or self.head.data == before:
            return
        if self.head.next.data == before:
            self.head = self.head.next
            return
        prev, curr = None, self.head
        while curr.next and curr.next.data != before:
            prev, curr = curr, curr.next
        if curr.next :
            prev.next = curr.next    
        print("Deletion done")

    def delete_after(self, after):
        temp = self.head
        while temp and temp.data != after:
            temp = temp.next
        if temp  and temp.next:
            temp.next = temp.next.next
        print("Deletion done")

    def search(self, target):
        temp = self.head
        while temp:
            if temp.data is target:
                return True
            temp = temp.next
        return False
    
    def print_list(self):
        temp = self.head
        while temp :
            print(f"{temp.data} -> ", end=" ")
            temp = temp.next
        print("None")

    def print_backwards(self):
        def printReverseHelper(self, node):
            if not node:
                return
            printReverseHelper(node.next)
            print(f"{node.data} -> ", end=" ")
        
        printReverseHelper(self.head)
        print('None')


def main():
    list = singlyLinkedList()

    while True:
     print("Menu: \n")
     print("1. Insertion at front\n")
     print("2. Insertion at last\n")
     print("3. Insertion before a given element\n")
     print("4. Insertion after a given element\n")
     print("5. Deletion at front\n") 
     print("6. Deletion at last\n")
     print("7. Deletion before a given element\n")
     print("8. Deletion after a given element\n")
     print("9. Search element\n")
     print("10. Print list\n")
     print("11. Print backwards\n")
     print("0. Exit\n") 
     choice = int(input("Enter your choice: "))

     if choice == 1:
        data = int(input("Enter the element to be inserted:"))
        list.add_front(data)
     elif choice == 2 :
        data = int(input("Enter the element to be inserted:"))
        list.add_last(data)
     elif choice == 3 :
        data = int(input("Enter the element to be inserted:"))
        before = int(input("Enter element before which it should be inserted: "))
        list.add_before(data, before)
     elif choice == 4 :
        data = int(input("Enter the element to be inserted:"))
        after = int(input("Enter element after which it should be inserted: "))
        list.add_after(data, after)
     elif choice == 5 :
        list.delete_front()
     elif choice == 6 :
        list.delete_last()
     elif choice == 7:
        before = int(input("Enter element before which it should be deleted: "))
        list.delete_before(before)
     elif choice == 8:
        after = int(input("Enter element after which it should be deleted: "))
        list.delete_after(after)
     elif choice == 9:
        target = int(input("Enter the element to be searched: "))
        if list.search(target):
            print("Element found in the list\n")
        else :
            print("Element not in the list\n")
     elif choice == 10:
        list.print_list()
     elif choice == 11:
        list.print_backwards()
     elif choice == 0:
        print("Exiting...\n")
        exit
     else :
        print("Invalid choice. Please try again")


if __name__ == "__main__":
    main()



        