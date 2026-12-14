t=int(input())
for _ in range(t):
    a,b,c=list(map(int,input().split()))
    n=a,b,c
    b=sorted(n)
    if b[0]+b[1]==b[2]:
        print("YES")
    else:
        print("NO")     

