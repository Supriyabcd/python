class Graph_adj_matrix:
    def __init__(self, vertices):
        self.V = vertices 
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]

    def add_edge(self, u, v):
        self.graph[u][v] = 1

    def remove_edge(self, u, v):
        self.graph[u][v] = 0

    def get_neighbours(self, u):
        return [v for v in range(self.V) if self.graph[u][v] == 1]
    
    def _str_(self):
        result = ""
        for row in self.graph:
            result += "".join(map(str, row)) + "\n"
        return result 
    
def main():
    vertices = int(input("Enter the number of vertices in the graph: "))
    g = Graph_adj_matrix(vertices)

    while True:
        print("\nGraph Menu: ")
        print("1. Add edge")
        print("2. Remove edge")
        print("3. Get the neighbours")
        print("4. Display the vertices")
        print("0. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 0:
            print("Exiting...")
            exit(0)
        elif choice == 1:
            u, v = int(input("Enter values of u & v:"))
            g.add_edge(u, v)
        elif choice == 2:
            u, v = int(input("Enter values of u & v:"))
            g.remove_edge(u, v)
        elif choice == 3:
            u = int(input("Enter value of u:"))
            g.get_neighbours(u)
        elif choice == 4:
            g._str_()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


