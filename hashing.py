'''hasing'''
class hash:
  def __init__(self,size =10):
    self.size=size
    self.hash_table=[[] for _ in range(self.size)]
  def _hash(self,key):
   return hash(key) % self.size
  def insert(self,key,value):
    index=self._hash(key)
    for pair in self.table[index]:
      if pair[0]==key:
         pair[1]=value
         return
    self.table[index].append([key,value])
  def  get(self,key):
    index=self._hash(key)
    for pair in self.table[index]:
      if pair[0]==key:
        return pair[-1]
    return None

h=hash()
h.insert("username","Saniya")
h.insert("username","Raza")
h.insert("role","student")
print(h.get("username"))