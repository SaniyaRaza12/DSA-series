def mergesort(l):
     if len(l)>1:
          mid=len(l)//2
          leftlist=l[:mid]
          rightlist=l[mid:]

          mergesort(leftlist)
          mergesort(rightlist)
          i=j=k=0
          while i<len(leftlist) and j<len(rightlist):
               if leftlist[i]<rightlist[j]:
                    l[k]=leftlist[i]
                    i+=1
               else:
                    l[k]=rightlist[j]
                    j+=1
               k+=1
          while i<len(leftlist):
               l[k]=leftlist[i]
               i+=1
               k+=1
          while j<len(rightlist):
               l[k]=rightlist[j]
               j+=1
               k+=1

l=[23,12,6,32,10,18]
print(mergesort(l))
print(l)
          
                  
      

      
