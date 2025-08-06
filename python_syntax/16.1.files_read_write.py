#### reading files ##############################

#open python from the desired files directory
# or send the directory as argument in open()

""" 
we can read a file with open(file, mode = "r") function. 
Open returns a file object to us 
read() method to read a file object completely

Python reads files by using a cursor .
After a file is read, the cursor is at the end.

When the open function is called, python and the file makes a connection 
and it remains until the close() method is called.

So in every read() call the cursor remains in its
previous position, not in the start.

seek(n) method to move the cursor to the nth character.
readline() to return a single line. stops when newline('\n') is found
readlines() to return the lines on a list

file.close() to close the connection
file.closed attribute to check if the connection is closed.

After closing the connection, any change on the file won't take affect.
"""

file = open("16.1.story.txt")
file.seek(0)         
file.read()
file.seek(4)
file.read()
file.readline()
file.closed      #returns true if connection is closed
file.close()
file.closed





"""
# with  blocks    : everything about file is inside a block and it gets closed automatically (by builtin __exit__() method)
#                   when getting out of the indentation

with open("16.1.story.txt") as file:
    file.read()

file.closed       #true
 
"""






### writing files ###########################################

## open(file, "w")
""" 
write() method  : it  doesn't add. it overrides the full file.
Creates new file if it doesn't exist already.
"""
with open("16.1.story.txt", "w") as file:
    file.write("Writing files is great\n")
    file.write("Here's another line of text\n")
    file.write("closing now, goodbye!\n")



with open("lol.txt", "w") as file:                     #new lol.txt file will be created
    file.write("Writing files is great\n")
    file.write("Here's another line of text\n")
    file.write("closing now, goodbye!\n")





## open(file, "a") 
"""
Appends at the end of the file.
No control over cursor. seek() doesn't work.
creats new file if it doesn't exist already.
"""
with open("16.1.story.txt", "a") as file:
    file.write("Writing files is great\n")
    file.write("Here's another line of text\n")
    file.write("closing now, goodbye!\n")





## open(file, "r+") 
"""
overrides the required data from start of the file.
cursor can be controlled.
doesn't create new file. only works with existing file. rest of the methods create new file.
"""  
with open("16.1.story.txt", "r+") as file:
    file.write("I am overriding you!")
    file.seek(100)
    file.write("cursor control proved!")






#file.truncate(size) : size = the size of the file (in bytes) after the truncate.
#                             Default is current position.


#### exercise #########################################
def copy(file_name, new_file_name):
    with open(file_name) as f1:
        data = f1.read()
    
    with open(new_file_name, "w") as f2:
        f2.write(data)
    

copy("16.1.story.txt", "16.1.story_copy.txt")



