print("Hello" [0])#İndex numbers are counted from 0 // u can also use negative numbers and it demonstrates last of all our string
print("Hello"[-1])
print("Hello"[-2])
print("123" + "456")# we can not make calculations with strings its gonna written 123456 on the output
print(22+22)# Python understands its a number from quotes 
print(222_222_222)#for bigger numbers we can use _ 
print(2.2222)#for point numbers we use float numbers 
print ( True )#boolean values are True and False without any quotes
print(False)
#len(1232134)#len()function doesnt work with numbers without using  integer data type 
print(type("Hello"))#When we use type() function it ll show our data type on output
print(type (1234))
print(type(2.2222))
print(type(True))#it calls like  a data type checkin 
## How we can make data type conversion?
print(int("123")+int("456"))
print(float("123.2321")+float("456.12321"))
print(round(float("124.53431"))+ round(float("312.312")))
print("Number of characters in your name is:" + str(len(input("Write your name please: "))))#we use str for converting integer to string
## in python you can not sum two different data types but you can use comma instead of sum// or u have to use conversion like that ; 
print("My age is" + " " + str(12))
##MATHEMATICAL OPERATIONS 
print(2+2)
print(2**3)##two ** is mean power of a 
print(3/2)#it calculates also decimal numbers 
print(3//2 )# it doesnt calculate decimal numbers only exact numbers 
## When u have certain operations on same line it starts from priority
print(2+2*4-10/2)
print((2+7)*4 - 6)
## BMI CALCULATİON
weight= float(input("Whats your body weight "))
height=float(input("Whats your height "))

print("Thanks its your BMI ") , print(round(weight/height**2))## for users I used round bc of no one could wanted decimal value for their BMI
## if we dont wanna round all numbers we can also use print(round (weight/height**2,2 )) its not gonna round last 2 decimal numbers 

name= "Arslan "
height=176 
gender=" Male "

print(f"Character skills:  , {name} {height}{gender}")
## FINAL PROJECT END OF THE DAY 
print("Welcome to the TIP calculator!")
bill= float(input("What was the total bill" ))
tip=float(input("How much percent would you like to tip?\n 12,15,17"))
amounttip= tip/100 
amountbill= amounttip+bill
people=int(input("How many people split to bill? "))
paying_calculation= (amountbill/people)  
print(f"Each person should pay {paying_calculation}")