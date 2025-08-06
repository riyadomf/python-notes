

print("He said,'Hello there!'" )


## string length   len(string)#############

print(len("Thats what she said!"))



## Escape characters: starts with "\"
# "\n"

newline = "hi \nthere"
print(newline)


#"\\"
str4 = "this is a backlash: \\"
print(str4)


#\"     \'

print("He said,\"Hello there!\"" )




## Concatanation  str1 + str2
str1 = "your "
str2 = "face"
print(str1+str2)


# +=       works for string also
str1 += str2
print(str1)


## unlike java '+' can't concat string and int without string format
# time = 5
# print("it's " + time + " p.m.!")      compiler error



## String formatting
#   F-Strings with {}            #turns whatever's inside the curly bracket into string

time = 5
print(f"it's {time+1} p.m.!")


## String index(indices) starts at 0

str1 = "Chuck"
print(str1[0])


# negative index will reverse the indexing starting from end(-1)
print(str1[-1])    # last character
print(str1[-2])    # 2nd last 


 

## we can multiply print by n and print n times
print("No cheating\n" *20)

## print without newline   print(str, end = replace newline with)

print("no newline", end = " ")
print("done")


print("gello ", "hello")





## string slices

# "meow meow meow"[10::1] = "bitch"  throws error  #str doesn't support assignment

string = "meow meow meow"[1::2]
print(string)



### swapping values in a list   a,b = b, a    : works like swap(a,b)

names = [ "James", "mak"]
names[0], names[1] = names[1], names[0]
print(names)






### check if a character is in a string: 'in'  'not in'  
decision = 'a' not in 'aeiou'
print(decision)


################# string methods #######################################




## str.lower()  ##############


## str.split()  ##############    # by default splits words from sentence
#  name, job, age =  "amir, student, 55".spit(",")  # splits by the argument(comma in this case) and returns them
    
print("amir, student, 55".split(","))


##  capitalizing first letter of every words of string#################


import string  #for string.capwords(" ")

#1st method         # can't handle (') and makes every other letter lowercase. as 'H' 
s = "tHe brown fox"
print(s.title())           
                          


#2nd method        #handles (') and makes every other letter lowercase as 'E'
s1 = "thEy're bill's friends from the UK" 
print(string.capwords(s1))    
  
 

#3rd method        #best. handles (') and other uppercase letters

s2 = "thEy're bill's friends from the UK" 
capped_string = " ".join([word[0].upper() + word[1:] for word in s2.split()])
print(capped_string)


#### replace ######################

s4 = " I am Mokhles"
s5 = s4.replace(" ", "")
print(s5)