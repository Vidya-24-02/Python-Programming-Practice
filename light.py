s=input()
count=0
maxi=0
start=0
pos=0
for i in range(len(s)):
    if s[i]=='0':
        count+=1
        if count==1:
            pos=i+1
        if count>maxi:
            maxi=count
            start=pos
    else:
        count=0
if maxi==0:
    print("ALL LIT")
else:
    print(maxi,start)