#########
# if condition:
#    do something
# elif condition:
#    ...
# else:
#    ....
#  ":" means there will be a indented block below typically of four space/one tab.
#  if any statement is not indented that means it's not part of the condition. it's alada statement

# name = input()

# if name=="Jon snow":
#     print("you know nothing")
# elif name=="Arya stark":
#     print("Valar morghulis")
# else: 
#     print("please don't watch season 8")


## Truthy and Falsy #################

# Any Individual value and any object can be True or False

# Truthy
# -> By default an object is True unless __bool__() method returns False or __len__() returns 0, when called with the object 
# -> Non-empty collections ( strings, lists, tuples, dictionaries, sets )
# -> non-zero Numeric values 
# -> True

# Falsy
# -> empty collections ( strings, lists, tuples, dictionaries, sets, ranges range(0))
# -> Zero of any numeric type (int 0, float 0.0, complex 0j)
# -> None, False


# name = input("Enter a name: ")
# if name:                   #if input string is None then it won't satisfy this condition.
#     print(name)
# else:
#     print("You didn't type anything")


#############################3
## == , != , < , > , <= , >=
## == and 'is' are similar but not same. 
## '==' checks if they have same value . 'is' checks if they are stored in the same place in memory
# ex:
# x = 13
# y = 13
# x==y  //True
# x is y //True bcs referencing 13 doesn't create an object in memory

# but
# a = [1,2]         //object created
# b = [1,2]      
# a==b         // True
# a is b      // False bcs a and b are pointing separate object in memory




## and, or, not  #################################

#2-8 2 dollar ticket
#65 or up 5 dollar ticket
#everyone else 10 dollar ticket : find this

# age = 21

# if not ((age>=2 and age<=8) or age>= 65):
#     print("10 dollar ticket")
# else:
#     print("2 to 5 dollar ticket")




## nested if . indentation is must ###############
 
# age = input()
# if age:
#     age = int(age)
#     if age>=21:
#         print("enter")
#     elif age>=18:
#         print("enter, but need a wristband")
#     else:
#         print("sorry")
# else:
#     print("empty string")        
    
     








