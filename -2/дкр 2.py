a=[1,2,3,7,11,13,15,23,64]
b=int(input('интервал от 1 до: '))
c=[b]
f=[]
z=b
while b!=1:
    b-=1
    c.append(b)
d=a+c
d.sort()
e=0
for i in range(len(d)-1):
    if d[e]!=d[e+1] and d[e]!=d[e-1]:
        f.append(d[e])
        e+=1
        if d[e]>z:
            break
    else:
        e+=1
if d[len(d)-1]!=d[len(d)-2] and d[len(d)-1]<=z:
    f.append(d[len(d)-1])
print(f)