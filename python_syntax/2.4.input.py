## input()      #by default converts input into string

inp = input()
print(type(inp))

#we can convert while taking input

inp = float(input())
print(type(inp))


#passing string through input

inp = input("Enter your name: \n")
print(inp)

## Exercise Mileage converter


print("How many kilometers did you run today?")
kms = float(input())
mile = round((kms/1.60934),2)
print(f"Your {kms} km ride is equal to {mile} mile")