
def bubblesort(list_item):
  for i in range(1,len(list_item)):
    for j in range(len(list_item)-i):
      if list_item[j]>list_item[j+1]:
        list_item[j],list_item[j+1]=list_item[j+1],list_item[j]
def modified_bubblesort(list_item):
  flag=False
  for i in range(1,len(list_item)):
    for j in range(len(list_item)-i):
      if list_item[j]>list_item[j+1]:
        list_item[j],list_item[j+1]=list_item[j+1],list_item[j]
        flag=True
    if not flag:
     break
list_item=[20,10,4,9,100,54,12]
bubblesort(list_item)
print(list_item)
modified_bubblesort(list_item)
print(list_item)