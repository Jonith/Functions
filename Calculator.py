def add(P,Q):
    return P+Q
def subtract(P,Q):
    return P-Q
def multiplication(P,Q):
    return P*Q
def division(P,Q):
    return P/Q

print("Calculator")
print("----------")
print("1.Addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")

choice=int(input("Enter choice 1,2,3,4:"))
num1=int(input("Enter your first number:"))
num2=int(input("Enter your second number:"))

if choice==1:
    print(num1,"+",num2,"=",add(num1,num2))
elif choice==2:
    print(num1,"-",num2,"=",subtract(num1,num2))
elif choice==3:
    print(num1,"*",num2,"=",multiplication(num1,num2))
elif choice==4:
    print(num1,"/",num2,"=",division(num1,num2))
else:
    print("Invalid input")
