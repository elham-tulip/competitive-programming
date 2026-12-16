t=int(input())
for _ in range(t):
    a,b,c=list(map(int,input().split()))
    m=a,b,c
    n=sorted(m) 
    print(n[1])     