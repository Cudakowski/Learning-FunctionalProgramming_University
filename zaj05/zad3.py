#!/usr/bin/python3

slownik = {}

def dek(fun):
    if(fun not in slownik):
        slownik[fun]={}
    def wrap(x):
        if(x not in slownik):
            slownik[fun][x]=fun(x)
        return slownik[fun][x]
    #slownik[fun]=wrap
    return wrap
    

def foo(x):
    return 3*x-1

wFoo=dek(foo)
print (slownik)


print (wFoo(5))

print (slownik[foo])

print (wFoo(6))

print (slownik[foo])

print (wFoo(5))

print (slownik[foo])


def goo(x):
    return 2*x-1

wGoo=dek(goo)
print (slownik)


print (wGoo(5))

print (slownik[goo])

print (wGoo(6))

print (slownik[goo])

print (wGoo(5))

print (slownik[goo])
