class heap:
 def Createheap(self,list1):
  for e in list1:
    self.insert(e)
 def insert(self,e):
  index=len(self.heap)
  parentIndex=(index-1)//2
  while index>0 and self.heap[parentIndex]<e:
    if index==len(self.heap):
      self.heap.append(self.heap[parentIndex])
    else:
      self.heap[index]=self.heap[parentIndex]
    index=parentIndex
    parentIndex=(index-1)//2
  if index==len(self.heap):
   self.heap.append(e)
 def top(self):
  if len(self.heap)==0:
    raise EmptyHeapException()
  return self.heap[0]
 def delete(self):
  if len(self.heap)==0:
    raise EmptyHeapException()
  if len(self.heap)==1:
    return self.heap.pop()
  else:
    max_value=self.heap[0]
    temp=self.heap.pop()
    index=0
    leftChildIndex=2*index+1
    rightChildIndex=2*index+2
    while leftChildIndex<len(self.heap):
      if rightChildIndex<len(self.heap):
        if self.heap[leftChildIndex]>self.heap[rightChildIndex]:
          if self.heap[leftChildIndex]>temp:
            self.heap[index]=self.heap[leftChildIndex]
          else:
            break
        else:
          if self.heap[rightChildIndex]>temp:
            self.heap[index]=self.heap[rightChildIndex]
            index=rightChildIndex
          else:
        
            break
      else:
         #NO right child
        if self.heap[leftChildIndex]>temp:
          self.heap[index]=self.heap[leftChildIndex]
          index=leftChildIndex
        else:
          break  
        leftChildIndex=2*index+1
        rightChildIndex=2*index+2
    self.heap[index]=temp
    return max_value
 def heapsort(self):
    sorted_list=[]
    try:
      while True:
        sorted_list.append(self.delete())
    except EmptyHeapException:
      pass
    return sorted_list


class EmptyHeapException(Exception):
  def __init__(self,msg="Heap is empty"):
    self.msg=msg
  def __str__(self):
    return self.msg

list1=[12,5,32,16,24,30,25]
h=heap()
h.Createheap(list1)
h.top()
