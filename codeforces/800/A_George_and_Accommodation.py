n=int(input())
free=0
for _ in range(n):
    p,q=map(int,input().split())
    p+=2
    if p<=q:
        free+=1
print(free)        
