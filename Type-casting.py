#typeconversion
#int to float
num1 = 10
num2 = 20
print("The sum of two numbers is :", num1+num2)
print("The sum of two numbers is :", float(num1)+float(num2))



#implicit type conversion:it is
# done automatically by Python
num3 = 10
num4 = 20.5
print("The sum of two numbers is :", num3+num4) # it is done automatically by Python

#explicit type conversion: it is done manually by the user
num5 = 10
num6 = 20.5
print("The sum of two numbers is :", int(num5)+int(num6)) # it is done manually by the user


#string to int
str1 = "10"
str2 = "20"
print("The sum of two numbers is :", int(str1)+int(str2)) # it is done manually by the user

num_conv=int(str2)
str3= 10
sum =num_conv+str3
print("The sum of str2 and str3 is:" , sum)

#typecasting is the process of converting one data type to another data type.
# It can be done in two ways: implicit type conversion and explicit type conversion.
# Implicit type conversion is done automatically by Python, while explicit type conversion is done manually by the user using built-in functions like int(), float(), str(), etc.
