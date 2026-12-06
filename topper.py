n=int(input())
res=[]
topper=""
high=0
for i in range(n):
    data=input().split()
    name=data[0]
    marks=list(map(int,data[1:]))
    fail=0
    total=0
    for j in range(5):
        if marks[j]<35:
            fail+=1
    if fail==1:
        for j in range(5):
            if marks[j]<35 and marks[j]>=30:
                marks[j]=35
                total=sum(marks)
                print(name+": Total",total,"PASS (Grace)")
                break
            else:
                total=sum(marks)
                print(name+": Total",total,"FAIL")
                break
    elif fail==0:
        total=sum(marks)
        print(name+": Total",total,"PASS")
    else:
        total=sum(marks)
        print(name+": Total",total,"FAIL")
    if fail==0 or (fail==1 and 30<=min(marks)):
        if total>high:
            high=total
            topper=name
if topper=="":
    print("Topper: none")
else:
    print("Topper:",topper)