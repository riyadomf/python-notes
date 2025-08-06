### {key_expression : value_expression for key, value in iterable_collection }

numbers = dict(first = 1, second =2, third = 3)
squared_numbers = {key: value**2 for key, value in numbers.items()}
print(squared_numbers)


dict1 = {num:num**2 for num in [1,2,3,4,5]}
print(dict1)




str1 = 'ABC'
str2 = '123'
compredict = {str1[i]:str2[i] for i in range(len(str1))}
print(compredict)



#### dict comprehension with conditional logic ###########
# key_expression or value_expression jetate conditional logic thakbe sheta () er vetor thakbe
num_list = [1,2,3,4,5,6]

paritycheck = {num: ('even' if num%2==0 else 'odd') for num in num_list}
print(paritycheck)



##################### dict from list of pairs
##
person = [["name", "Jared"], ["job", "Musician"], ["city", "Bern"]]
answer = {k:v for k,v in person}

## easy
person = [["name", "Jared"], ["job", "Musician"], ["city", "Bern"]]
answer = dict(person)

print(answer)














