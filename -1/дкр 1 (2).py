import math
import numpy as np
y=0
for x in np.arange (-9,5,0.1,float):
    if x<-7:
        y=8/x**(0.1*x)
        print (y)
    if 0<=x<3:
        y=(x**(0.1*x)/x**(0.1*x))*(math.sin(x)/math.tan(x))
        print(y)
    if 3<=x:
        math.log(x)*math.sin(x)-math.tan(x)
        print(y)