#!/usr/bin/python3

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
