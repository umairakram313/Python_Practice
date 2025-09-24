from functools import reduce

x=5
y=5

#input and output
#z=int(input("Enter a number: ")) # int func converts it to integer, otherwise it is string by default
#print("number x3 is ", z*3)

#z, w=input("pls enter your first and last name ").split()
#print("So your name is ", z, "and", x)

#if-else
if x==y:
    print("I love Pakistan")
elif x>y:
    print("not equal")
else:
    print("I love India")

tuple1={1,2,3,4,5}

#conditional loops
for item in tuple1:
    #print(item)
    pass

x=5
while x<8:
    #print(x)
    x+=1 

#python's switch case is match-case

number=5

match number:
    case 1:
        #print("Thats one rizzi")
        pass
    case 2:
        #print("yes is a two!!")
        pass
    case 4|6:
        #print("Yeh agya Wrench mai")
        pass
    case _:
        #print("Oayy")
        pass

m=6
n=6
l= m is not n
#print(l)

#functions in python:
def yonigga(name):
    #print("my name is", name)
    return

#args and kwargs

def posArgs(*args):
    for i in args:
        #print(i)
        pass
    return

def keyArgs(**kwargs):
    for key, value in kwargs.items():
        #print(key, ":", value)
        pass
    return


#lambda funcs
lul=lambda x: x*2
#print(lul(3))

#map, reduce and filter
a=[1,2,3,4,5]
b=map(lambda x: x**2, a)

c=reduce(lambda x,y: x+y, a)

d=filter(lambda x:x%3==0, a)
#print(list(d))

#class

class car:
    def __init__(self, name, model_year, type):
        self.name=name
        self.model_year=model_year
        self.type=type
    def car_details(self):
        #print("Car name:", self.name, "Car Type:", self.type, "Car model year:", self.model_year)
        pass

#inheritance
class Toyota(car):
    company_name="Toyota"
    def __init__(self, name, model_year, type):
        super().__init__(name, model_year, type)
    def car_details(self):
        #print("Car name:", self.company_name ,self.name, ", Car Type:", self.type, ", Car model year:", self.model_year)
        pass

lexuspak=Toyota("Lexus", 2016, "automatic")
lexuspak.car_details()

#Python OOP example
class Bank:
    def __init__(self, bank_name):
        self.__bank_name=bank_name

class bank_account(Bank):
    accno=0
    def __init__(self, bank_name, name, bank_balance):
        super().__init__(bank_name)
        self.__name=name
        self.__bank_balance=bank_balance
        return
    def deposit(self, amount):
        self.__bank_balance+=amount
        return
    def withdraw(self, withdraw_amount):
        self.__bank_balance-=withdraw_amount
        return
    def get_bank_balance(self):
        return self.__bank_balance
    

Umairs_Account=bank_account("HBL", "Umair", 30_000)
print("current bank balance:", Umairs_Account.get_bank_balance())
Umairs_Account.deposit(10_000)
print("bank balance after deposit:", Umairs_Account.get_bank_balance())

#exception handling
while True:
    try:
        inputa=int(input("pls enter a number"))
        res=1/inputa
    except ZeroDivisionError:
        print("cant divide by zero")
    except ValueError:
        print("invalid input")
    else:
        print("res is", res)
        break
print("the END")

#file handling

file = open("you.txt", "w")
file.write("yonigga!")
file.close()

rile = open("you.txt", "r")
content=rile.read()
print(content)

