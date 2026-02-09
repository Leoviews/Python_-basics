def add(*args): # * takes input as tuple
    type(print(args))
    total=0
    for n in args:
        total = total+n
    return total

# print(add(1,2,3,4,5,6,7,8,9,10))

def calculate(n,**kwargs): # input as dictionary
    # type(print(kwargs))
    # for key,value  in kwargs.items():
        # print(key)
        # print(value)
    n += kwargs["add"]
    n *= kwargs["multiply"]
    print(n)


calculate(2,add=3,multiply=5)


# class Car:
#
#     def __init__(self,**kwargs):
#         self.make =kwargs["make"]
#         self.model = kwargs["model"]
#
# my_car = Car(make="Nissan")
# print(my_car.make)


# if we dont mention argument while calling it will give you an error
#to avoid that use .get() function


class Car:

    def __init__(self,**kwargs):
        self.make =kwargs.get("make")
        self.model = kwargs.get("model")
        self.color = kwargs.get("color")
        self.seats = kwargs.get("seats")

my_car = Car(make="Nissan",model="Skyline")
print(my_car.make)