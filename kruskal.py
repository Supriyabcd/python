class Graph_adj_list:
    def _init_(self, vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self, u, v, w):
        self.graph.append([u,v,w])

    def find(self, parent, i):
        if parent[i] == i:
            return i
        return self.find(parent, parent[i])
    
    def union(self, parent, rank, x, y):
        root_x = self.find(parent, x)
        root_y = self.find(parent, y)

        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1

    def kruskal_mst(self):
        result = []
        i, e = 0,0

        self.graph = sorted(self.graph, key=lambda item: item[2])

        parent = []
        rank = []

        for node in range(self.V):
            parent.append(node)
            rank.append(0)

        while e < self.V - 1:
            u, v, w = self.graph[i]
            i += 1
            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:
                e += 1
                result.append([u, v, w])
                self.union(parent, rank, x, y)

        print("Edges in the constructed MST")
        for u, v, w in result:
            print(f"{u} -- {v} == {w}")

if __name__ == "__main__":
    vertices = int(input("Enter the no. of vertices : "))

    g = Graph_adj_list()

    while True:
        choice = int(input("To add edges,  enter 1 else enter 0\n"))
        if choice == 1 :
            values = input("Enter values of u, v and w :").split()
            u, v, w = map(int, values)
            g.add_edge(u, v, w)
        elif choice == 0:
            break
    g.kruskal_mst()