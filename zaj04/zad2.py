#!/usr/bin/python3
from math import cos
from math import sqrt

a=3
init=69

def gen(g,temp=init):
    while(1):
        temp=g(temp)
        yield temp


gen1=gen(lambda x: cos(x))
gen2=gen(lambda x: 1+ 1/x)
gen3=gen(lambda x: (x+a/x)/2)

e=1e-5
tm2=init

while(1):
    tm1=next(gen1)
    #print(tm1)
    if(abs(tm2-tm1)<e):
        break
    tm2=tm1

print("gen1:" )
print(tm1)
tm2=init

while(1):
    tm1=next(gen2)
    #print(tm1)
    if(abs(tm2-tm1)<e):
        break
    tm2=tm1

print("gen2:" )
print(tm1)
tm2=init

while(1):
    tm1=next(gen3)
    #print(tm1)
    if(abs(tm2-tm1)<e):
        break
    tm2=tm1

print("gen3:" )
print(tm1)

print("sqrt(a):" )
print(sqrt(a))#dla porownania z gen3
