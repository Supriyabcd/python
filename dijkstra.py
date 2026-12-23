import heapq

class Graph:
    def __init__(self, vertices) :
        self.V = vertices
        self.graph = [[] for _ in range(vertices)]

    def add_edge(self, u, v, w):
        self.graph[u].append((v, w))
        self.graph[v].append((u, w)) 
        #if graph is directed, remove this line

    def dijkstra(self, src):
        distances = [float('inf')]* self.V
        distances[src] = 0
        min_heap = [(0, src)]

        while min_heap:
            current_distance, u = heapq.heappop(min_heap)
            if current_distance > distances[u]:
                continue

            for v, weight in self.graph[u]:
                distance = current_distance + weight
                if distance < distances[v]:
                    distances[v] = distance
                    heapq.heappush(min_heap, (distance, v))
            print("Vertex \t Distance from source")
            for i in range(self.V):
                print(f"{i}\t{distances[i]}")

g = Graph(5)
g.add_edge(0, 1, 10)
g.add_edge(0, 4, 3)
g.add_edge(1, 2, 2)
g.add_edge(1, 4, 4)
g.add_edge(2, 3, 9)
g.add_edge(3, 2, 7)
g.add_edge(4, 1, 1)
g.add_edge(4, 2, 8)
g.add_edge(4, 3, 2)

g.dijkstra(0)