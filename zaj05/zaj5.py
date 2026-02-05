#!/usr/bin/python3

###########################################################################################################
print("****** zad1 ******\n")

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

###########################################################################################################
print("\n****** zad2 ******\n")

orders = [{"product": "Laptop", "price": 3000, "quantity": 1}, 
{"product": "Smartphone", "price": 800, "quantity": 5}, 
{"product": "Headphones", "price": 200, "quantity": 5},
{"product": "Mouse", "price": 150, "quantity": 1}, ]

def filter_by_min_value(min):
    def fun(x):
        #print (x["price"])
        return (x["price"]*x["quantity"])>=min
    return fun

filtered_orders = list(filter(filter_by_min_value(1000), orders))

print (filtered_orders)

###########################################################################################################
print("\n****** zad3 ******\n")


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
