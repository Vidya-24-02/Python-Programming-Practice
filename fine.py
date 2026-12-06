n=int(input())
res=[]
for i in range(n):
    name,taken,returned=input().split()
    taken=int(taken)
    returned=int(returned)
    res.append([name,taken,returned])
total=0
for i in res:
    dtaken=i[2]-i[1]
    if i[2]<=i[1]:
        print(i[0],": INVALID")
        continue
    if dtaken<=14:
        fine=0
    elif dtaken>=15 and dtaken<=21:
        fine=(dtaken-14)*2
    elif dtaken>=22 and dtaken<=100:
        fine=(7*2)+(dtaken-21)*5
    total+=fine
    print(i[0],":",dtaken,"days, fine",fine)
print("Collected:",total)
