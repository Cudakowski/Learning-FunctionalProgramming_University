#!/usr/bin/python3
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



a= (((2, '+', 5), '-', 2), '+', 5)
b= (((2, '*', 3), '-', 2), '*', 3)

print("wynik: ", reduce(a)) 
print("wynik: ", reduce(b)) 
