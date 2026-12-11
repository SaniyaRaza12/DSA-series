class Queue:
  def __init__(self):
    self.item=[]
  def is_empty(self):
    return len(self.item)==0
  def enqueue(self,data):
    self.list.append(data)
  def dequeue(self):
    if not self.is_empty():
      return self.item.pop(0)
    else:
      print("queue is empty")
  def get_front(self):
    if not self.is_empty():
      return self.item[0]
    else:
      raise IndexError("queue is empty")
  def get_rear(self):
      if not self.is_empty():
        return self.item[-1]
      else:
        raise IndexError("queue is empty")
q=Queue()
class Graph:
  def __init__(self,vno):
    self.vertex_count=vno;
    self.adj_matrix=[[0]*vno for e in range(vno)]
  def add_edge(self,u,v,weight=1):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
      self.adj_matrix[u][v]=weight
      self.adj_matrix[v][u]=weight
    else:
      print("invalid vertex!")
  def remove_edge(self,u,v):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
          self.adj_matrix[u][v]=0
          self.adj_matrix[v][u]=0
    else:
      print("Invalid Vertex!")
  def has_edge(self,u,v):
    if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
          return self.adj_matrix[u][v]!=0
    else:
      print("Invalid Vertex!")
  def print_egde(self):
    for n in self.adj_matrix:
      print(" ".join(map(str,n)))
g=Graph(5)
g.add_edge(1,2,40)
g.add_edge(2,4,61)
g.add_edge(2,3,10)
g.add_edge(3,4,23)
g.print_egde()

queue=[]
visited=[]
def BFS(g,visited,node):
   matrix=g.adj_matrix
   num_vertices=len(matrix)
   visited.append(node)
   queue.append(node)
   while queue:
    m=queue.pop(0)
    print(m,end=" ")
    for neighbours in range(num_vertices):
      if matrix[m][neighbours] !=0 and neighbours not in visited:
       visited.append(neighbours)
       queue.append(neighbours)
    print("Already accessed nodes: ",visited)
BFS(g,visited,4)

class stack:
  def __init__(self):
    self.item=[] 
  def is_empty(self):
    return len(self.item)==0
  def push(self,data):
    if not self.is_empty():
      self.item.append(data)
    else:
      print("stack is empty")
  def pop(self):
    if not self.is_empty():
      return self.item.pop()
    return None
  def peek(self):
    if not self.is_empty():
      return self.item[-1]
    return None
stack=[]
visited_df=[] 
def DFS(g,visited,node):
  matrix=g.adj_matrix
  num_vertex=len(matrix)
  visited.append(node)
  stack.append(node)
  while not stack:
    m=stack.pop()
    print(m,end=" ")
    for neighbours in range(num_vertex):
      if matrix[m][neighbours] !=0 and neighbours not in visited:
        visited.append(neighbours)
        stack.append(neighbours)
  print("Already accessed nodes: ",visited)
DFS(g,visited_df,4)


    


    
    