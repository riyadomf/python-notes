##range##############

# range(n)   0 thru n-1              exclusive n

# range(start,end)                   start thru end-1

#range(start, end, step)             step means how many to skip.
#                                    also which way to count. up(+) or down(-).






# range(6)
# range(1,7)
# range(2,16,2)

# for i in range(16,2,-2):
#     print(i)


## repeater exercise
# inp = int(input("How many times do I have to tell you? "))
#                     # print("Clean up\n"* 20)

# for i in range(inp):
#     print("Clean up")


## Unlucky numbers exercise

for i in range(1,21):
    if i==4 or i==13:
        print(f"{i} is unlucky!")
    elif i%2==0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")