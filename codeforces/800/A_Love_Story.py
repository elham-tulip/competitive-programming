t=int(input())
n="codeforces"

for _ in range(t):
    s=input()
    count=0
    for i in range(len(s)):
        if s[i]!=n[i]:
            count+=1
    print(count)        
