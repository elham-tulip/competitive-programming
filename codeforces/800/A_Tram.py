t=int(input())

maxi=0
z=0
for _ in range(t):
     a,b=list(map(int,input().split()))
     z=z-a+b
     
     maxi=max(z,maxi)
print(maxi)
    
