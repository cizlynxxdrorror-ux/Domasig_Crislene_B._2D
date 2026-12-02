
class Graph:


    def __init__(self, V):
        self.__V = V
        self.__adj = []

        
        for i in range(V):
            self.__adj.append([])

    
    def addEdge(self, u, v):
        self.__adj[u].append(v)
        self.__adj[v].append(u)

        
    
    def neighbors(self, u):
        return self.__adj[u]


    def display(self):
        print("Adjacency List:")
        for i in range(self.__V):
            print(i, ":", self.__adj[i])


    def dfsFrom(self, start):
        visited = [False] * self.__V

        print("\nRecursive DFS Traversal:")
        self._dfs_helper(start, visited)
        print()


    def _dfs_helper(self, u, visited):

      
        visited[u] = True

        
        print(u, end=" ")

        
        for v in self.neighbors(u):
            if not visited[v]:
                self._dfs_helper(v, visited)


    def iterative_dfs(self, start):
        visited = [False] * self.__V
        stack = []

        
        stack.append(start)

        print("\nIterative DFS Traversal:")

        while stack:

            
            u = stack.pop()

            
            if visited[u]:
                continue

            
            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    
    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V

        
        queue = []

        
        visited[start] = True
        distance[start] = 0
        queue.append(start)

        print("\nBFS Traversal:")

        while queue:

            
            u = queue.pop(0)
            print(u, end=" ")

            
            for v in self.neighbors(u):

                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()

        print("Distance:", distance)
        print("Parent:", parent)



if __name__ == "__main__":


    g = Graph(6)


    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 3)
    g.addEdge(1, 4)
    g.addEdge(2, 5)
    g.addEdge(4, 5)


    g.display()

    g.dfsFrom(0)

    
    g.iterative_dfs(0)


    g.bfs(0)
