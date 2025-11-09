import math
x=int(input())
y=0
if x<-7:
    y=8/x**(0.1*x)
    print (y)
if -7<=x<0:
    y=math.log(x)/10
    print(y)
if 0<=x<3:
    y=(x**(0.1*x)/x**(0.1*x))*(math.sin(x)/math.tan(x))
    print(y)
if 3<=x:
    y=math.log(x)*math.sin(x)-math.tan(x)
    print(y)