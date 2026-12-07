k,n,w=list(map(int,input().split()))
x=0
if k>1:
  for  i in range(w+1):
     m=i*k
     x+=m
   
  print(x-n)    