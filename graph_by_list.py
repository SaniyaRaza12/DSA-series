class graph:
  def __init__(self,vno):
    self.vertex_count=vno
    self.adj_list={v:[] for v in range(vno)}
  def add_edge(self,u,v,weight):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
      self.adj_list[u].append((v,weight))
      self.adj_list[v].append((u,weight))
    else:
      print("Invalid Vertex!")
  def remove_edge(self,u,v):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
      self.adj_list[u]=[(vertex,weight) for vertex,weight in self.adj_list[u] if vertex!=v]
      self.adj_list[v]=[(vertex,weight) for vertex,weight in self.adj_list[v] if vertex!=u]
    else:
      print("Invalid Vertex!")
  def has_edge(self,u,v):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
      return any(vertex==v for vertex,weight in self.adj_list[u])
    else:
      print("Invalid Vertex!")
  def print_adj_list(self):
    for vertex, n in self.adj_list.items():
       print("V",vertex,":",n)

g=graph(5)
g.add_edge(1,1,5)
g.add_edge(0,4,2)
g.add_edge(2,1,10)
g.add_edge(4,4,7)
g.add_edge(4,4,7)
g.print_adj_list()
g.remove_edge(0,4)
g.print_adj_list()