'''Linear Search'''
def linearsearch(list1,item):
  for i in range(len(list1)):
    if list1[i]==item:
      print("item found!")
      return list1[i]
  else:
    print("!not found")
list1=[60,12,56,32,45,28,16,29,55]
print(linearsearch(list1,16))

'''binary search'''

def bubblesort(list1):
  flag=False
  for i in range (1,len(list1)):
    for j in range(len(list1)-i):
      if list1[j]>list1[j+1]:
         list1[j],list1[j+1]=list1[j+1],list1[j]
         flag=True
      if not flag:
        break

def binarysearch(list1,item):
  bubblesort(list1)
  low=0
  high=len(list1)-1
  while low<=high:
   mid=(low+high)//2
   if list1[mid]==item:
     return item
   elif list1[mid]>item:
     high=mid-1
   else:
     low=mid+1
  return ("item not found")

list2=[23,45,56,57,60,63,67,71,73]
print(binarysearch(list1,16))
