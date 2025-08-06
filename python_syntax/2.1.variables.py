
print("hello","voch", sep = " s ", end = "")
""" print documentation:
print(value, ..., sep=' ', end='\n', file=sys.stdout, flush=False)

Prints the values to a stream, or to sys.stdout by default.
Optional keyword arguments:
file:  a file-like object (stream); defaults to the current sys.stdout.
sep:   string inserted between values, default a space.
end:   string appended after the last value, default a newline.
flush: whether to forcibly flush the stream
"""


a,b,c = 1,3,2    #multiple assigning
print(a,b,c)


## Naming restrictions
# - variables must start with letters or underscores 
# - must consist of letters, numbers or underscores
# - names are case sensitive  # CATS != cats
# - can't use keyword  ex: int, str, dict    # using str as var_name will delete and override the initial data type str. we can't use str as data type then.


## Naming conventions
# - variables should be snake_case      (exception: Class(UpperCamelCase))
# - should be lowercase  (exceptions: constants(PI))
# - private or "should be left alone" variables should start and end with two underscore(dunder) ex: __no_touchy__
