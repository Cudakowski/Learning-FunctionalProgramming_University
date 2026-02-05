#!/usr/bin/python3


###########################################################################################################
print("****** zad1 ******\n")



a=["hello","0","to 2 centy","x","but o nr 44","3 wilgi"]
#print(a)

b=list(enumerate(a))
#print(b)

c=list(filter(lambda x: str(x[0]) in x[1], b))
#print(c)

d=list(map(lambda x: x[1], c))

print(d)


###########################################################################################################
print("\n****** zad2 ******\n")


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



###########################################################################################################
print("\n****** zad3 ******\n")


e = ((1,'+', 6), '*', (2,'+', 7))

def reduce(e):

    if(type(e)==int or type(e)==float):
        return e

    if(type(e)==tuple and len(e)==3):
        if(e[1]=='+'):
            return( reduce(e[0]) + reduce(e[2]))
        if(e[1]=='-'):
            return( reduce(e[0]) - reduce(e[2]))
        if(e[1]=='*'):
            return( reduce(e[0]) * reduce(e[2]))
        if(e[1]=='/'):
            return( reduce(e[0]) / reduce(e[2]))




print("wynik: ", reduce(e)) # 63


#inne przykłady z polecenia

#a= (((2, '+', 5), '-', 2), '+', 5)
#b= (((2, '*', 3), '-', 2), '*', 3)

#print("wynik: ", reduce(a)) 
#print("wynik: ", reduce(b)) 
