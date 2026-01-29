class Graph:
    def __init__(self):
        self.adj_list={}
    def print_graph(self):
        for vertex in self.adj_list:
            print(f"Vertex {vertex} : {self.adj_list[vertex]}")
    def add_vertex(self,vertex):
        if vertex not in self.adj_list.keys():
            self.adj_list[vertex] = []
            return True
    def add_edge(self,v1,v2):
        if v1 not in self.adj_list.keys() or v2 not in self.adj_list.keys():
            return False
        self.adj_list[v1].append(v2)
        self.adj_list[v2].append(v1)
        return True
    def remove_edge(self,v1,v2):
        if v1 in self.adj_list.keys() or v2 in self.adj_list.keys():
            try:
                self.adj_list[v1].remove(v2)
                self.adj_list[v2].remove(v1)
            except:
                pass
            return True
        return False
    def remove_vertex(self,vertex):
        if vertex in self.adj_list.keys():
            for edge in self.adj_list[vertex]:
                self.adj_list[edge].remove(vertex)
            del self.adj_list[vertex]
            return True
        return False
            
myGraph = Graph()
myGraph.print_graph()
myGraph.add_vertex('A')
myGraph.add_vertex('B')
myGraph.add_vertex('C')
myGraph.add_vertex('D')
myGraph.add_edge('A','B')
myGraph.add_edge('B','C')
myGraph.add_edge('C','A')
myGraph.remove_edge('A','D')
myGraph.remove_vertex('C')
myGraph.print_graph()