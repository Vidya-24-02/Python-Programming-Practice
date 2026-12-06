s=input()
d,m=map(int,s.split("/"))
days=[31,28,31,30,31,30,31,31,30,31,30,31]
if m<1 or m>12:
    print("Invalid Date")
elif d<1 or d>days[m-1]:
    print("Invalid Date")
else:
    n=d
    for i in range(m-1):
        n+=days[i]
    week=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
    day=week[(n-1)%7]
    if day=="Saturday" or day=="Sunday":
        print(day,"Day",n,"Holiday")
    else:
        print(day,"Day",n,"Working")
