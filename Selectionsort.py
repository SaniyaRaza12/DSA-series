def Selectionsort(lists):
  n=len(lists)
  for i in range(n):
    min_value=i
    for j in range(i+1,n):
      if lists[min_value]>lists[j]:
        min_value=j
      lists[i],lists[min_value]=lists[min_value],lists[i]

lists=[12,4,32,16,24,54,23,10]
Selectionsort(lists)
print(lists)