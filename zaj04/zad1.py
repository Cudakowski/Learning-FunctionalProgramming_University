#!/usr/bin/python3


a=["hello","0","to 2 centy","x","but o nr 44","3 wilgi"]
#print(a)

b=list(enumerate(a))
#print(b)

c=list(filter(lambda x: str(x[0]) in x[1], b))
#print(c)

d=list(map(lambda x: x[1], c))

print(d)


