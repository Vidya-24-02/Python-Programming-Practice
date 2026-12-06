s=list(map(str,input().split()))
tc=0
Cc=0
sc=0
vc=0
pc=0
ic=0
for i in s:
    if i=='T' or i=='t':
        tc+=1
    elif i=='C' or i=='c':
        Cc+=1
    elif i=='S' or i=='s':
        sc+=1
    elif i=='V' or i=='v':
        vc+=1
    elif i=='P' or i=='p':
        pc+=1
    else:
        ic+=1
if tc>0:
    print("Tea X",tc,"=",tc*10)
if Cc>0:
    print("Coffee X",Cc,"=",Cc*15)
if sc>0:
    print("Samosa X",sc,"=",sc*12)
if vc>0:
    print("Vada X",vc,"=",vc*8)
if pc>0:
    print("Puff X",pc,"=",pc*20)
if ic>=0:
    print("Invalid codes:",ic)
print("Total:",(tc*10)+(Cc*15)+(sc*12)+(vc*8)+(pc*20))