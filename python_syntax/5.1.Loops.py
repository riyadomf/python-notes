## for ####################

# for item in iterable_object:           #item is a temporary variable like i
#     do something with item          ##item will have the value of iterable_object not index.


# for char in "hello":
#     print(char)

# for i in range(1,8):                  #range(start,end) inclusive start, exclusive end
#     print(i)
#     print(i*i)



## while #################

# while condition:
#     statement

# msg = input("enter password: ")
# while msg!= "banana":
#     print("wrong")
#     msg =  input("enter password: ")
# print("correct")



##emoji exercise
#print("\U0001f600")   #emoji


# for x in range(3):
#     for num in range(1,10):
#         print("$" * num)


# temp = 4
# for num in range(1,10):
#     if(num%2!=0):
#         print(" "*temp, end = " ")
#         print("$" * num)
#         temp-=1


# temp = 4
# for num in range(1,10):
#     if(num%2!=0):
#         print(" "*temp, "$" * num)
#         temp-=1



## break
while True:
    command = input("Type exit to exit: ")
    if command == "exit":
        break


