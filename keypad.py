s=input().lower()
keys=["abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]
d={}
for i in range(len(keys)):
    for j in range(len(keys[i])):
        d[keys[i][j]]=str(i+2)*(j+1)
d[" "]="0"
res=[]
total=0
prev=""
for i in s:
    press=d[i]
    res.append(press)
    total+=len(press)
    if prev!="" and i!=" " and prev!=" ":
        if press[0]==d[prev][0]:
            total+=2
    prev=i
print(*res)
print(total)