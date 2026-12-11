
def quicksort(item):
  if len(item)<=1:
   return item
  else:
   pivot=item[0]  
   lesser=[x for x in item[1:] if x<=pivot]
   greater=[x for x in item[1:]  if x>pivot]
   return quicksort(lesser)+[pivot]+quicksort(greater)

item=[56,12,30,18,24,29,54,38]
print(quicksort(item))


