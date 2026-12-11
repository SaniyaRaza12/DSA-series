def insertionsort(items):
  sorted_items=[]
  for i in range(1,len(items)):
   sorted_items=items[i]
   j=i-1
   while sorted_items<items[j] and j>=0:
     items[j+1]=items[j]
     j-=1
   items[j+1]=sorted_items
     
items=[12,5,32,16,24,30,25]
insertionsort(items)
print(items)

 
