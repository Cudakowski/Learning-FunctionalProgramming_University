#!/usr/bin/python3

def for_list(fun):
    def every(x):
        if not x:
            return[]
        return [fun(x[0])] + every(x[1:])
    return every

def x2(x): 
    return (x+2)*x 

lx2 = for_list(x2) 
d = [2,4,5,0.56] 
r = lx2(d)

print (r)
