n=int(input())
p=list(map(int,input().split()))
A=[0]*n
for i in range(n):
    A[p[i]-1]=i+1

print(*A)
