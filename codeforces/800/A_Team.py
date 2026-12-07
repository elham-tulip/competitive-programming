t=int(input())
sol=0
for _ in range(t):
    
    a,b,c=list(map(int,input().split()))
    m=a,b,c
    if m.count(1)>1:
         sol+=1
    else:
        sol+=0
print(sol)        
