class Stack:
    def __init__(self):
        self.stack = []

    def Push(self, data):
        self.stack.append(data)
        print(f'{data} pushed to the stack \n')

    def Pop(self):
        if not self.stack:
            print('Stack is empty. Cannot pop \n')
        else:
            topValue = self.stack.pop()
            print(f'{topValue} popped from stack \n')


    def Top(self):
        if not self.stack:
            print('Stack is empty. No top element')
        else:
            print(f'Top element is {self.stack[-1]} \n')

    def PrintStack(self):
        if not self.stack:
            print('Stack is empty\n')
        else :
            print("Stack elements: ", end = " ")
            print(" ".join(map(str,reversed(self.stack))))

def main():
    S = Stack()

    while True:
        print("Menu :")
        print("1. Push")
        print("2. Pop")
        print("3. Top element")
        print("4. Print") 
        print("0. Exit")
        choice = int(input("Enter you choice:"))

        if choice == 1 :
            data = int(input("Enter integer to be pushed:"))
            S.Push(data)
        elif choice == 2 :
            S.Pop()
        elif choice == 3 :
            S.Top()
        elif choice == 4 :
            S.PrintStack()
        elif choice == 0:
            print("Exiting...\n")
            exit(0)
        else :
            print("Invalid choice. Please try again. \n")

if __name__ == "__main__":
    main()