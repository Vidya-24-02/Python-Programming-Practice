capacity=int(input())
N=int(input())
weight=[]
res=[]
for i in range(N):
    w=int(input())
    weight.append(w)
sum=0
count=0
for i in weight:
    if sum+i>capacity:
        break
    sum+=i
    count+=1
if count==N:
    print("ALL IN",sum)
else:
    print(count,sum,"WAITING",N-count)