s=input()
upper=0

for x in s:
     if x !=x.lower():
          upper+=1
if upper>len(s)-upper:
     print(s.upper())
else:
     print(s.lower())          
                     
