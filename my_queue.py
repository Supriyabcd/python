from collections import deque
  
class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, value):
        self.queue.append(value)
        print(f"{value} enqueued to the queue.\n")

    def dequeue(self):
        if not self.queue:
            print("Queue is empty. Cannot dequeue\n")
        else:
            front_value = self.queue.popleft()
            print(f"{front_value} dequeued from the queue\n")

    def front_value(self):
        if not self.queue:
            print("Queue is empty. No front element\n")
        else:
            print(f"Front element is:{self.queue[0]}\n")

    def display(self):
        if not self.queue:
            print("Queue is empty\n")    
        else:
            print("Queue elements: ", end="")
            print(" ".join(map(str,self.queue)))

def main():
    q = Queue()

    while True:
        print("\nQueue Menu:")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek Front")
        print("4. Display Queue")
        print("0. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            value = int(input("Enter value to enqueue: "))
            q.enqueue(value)
        elif choice == 2:
            q.dequeue()
        elif choice == 3:
            q.front_value()
        elif choice == 4:
            q.display()
        elif choice == 0:
            print("Exiting...")
            exit(0)       
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
