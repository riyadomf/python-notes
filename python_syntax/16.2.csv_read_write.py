### csv files : common file format for tabular data 
"""
1st row contains headers 
next rows are corresponding data seperated by comma

csv module to work with csv files . Better then traditional read and write.
"""


### read by csv module ############################
"""
reader(file, delimiter = ',') : returns an iterator where each row is a separate list.
                                    1st row of the list is the header.
DictReader(file, delimiter = ',') : returns an iterator where each row is a OrderedDict.
                                    Headers are automatically set as key of the OrderedDict

delimiter = ',' as default, we can pass other characters.
"""

from csv import reader

with open("16.2.fighters.csv") as file:
    csv_reader = reader(file)
    header = next(csv_reader)          #iterate once to get the header.
    data = list(header)
    print(data)
    for row in csv_reader:
        print(row)                  #alreadey iterated once. so header will not appear



from csv import DictReader

with open("16.2.fighters.csv") as file:
    csv_reader = DictReader(file)
    for row in csv_reader:
        print(row)                  



### write by csv module ############################
"""
writer(file) function returns a writer object on which we can 
    write using list 
    by writerow(list) method 


DictWriter(file, fieldnames) function returns a writer object on which we can
    write using dictionaries.
    fieldnames is kwarg for the DictWriter specifying headers(as list).
    writeheader() is method on a writer to write header row
    writerow(dict) is method on a writer to write row based on a dictionary



creates new file if it doesn't exist already
"""
## writer(file) #######
from csv import writer

with open("16.2.cats.csv", "w") as file:
    csv_writer = writer(file)
    csv_writer.writerow(["Name", "Age"])     #  Headers
    csv_writer.writerow(["Tulu", 2])
    csv_writer.writerow(["Bulu", 1])



# read a csv file then Capitalize and write in another file
 
with open("16.2.fighters.csv") as file:
    csv_reader = reader(file)
    data = [[col.upper() for col in row] for row in csv_reader]
    
with open("16.2.1.fighters.csv","w") as file:
    csv_writer = writer(file)
    for row in data:
        csv_writer.writerow(row)



##   Dictwriter(file, fieldnames = header) ###
from csv import DictWriter
with open("16.2.cats.csv", "w") as file:
    headers = ["Name", "Breed", "Age"]
    csv_writer = DictWriter(file, fieldnames = headers)
    csv_writer.writeheader()
    csv_writer.writerow({
        "Name": "Ghibli",
        "Breed": "persian",
        "Age"  : 10
    })


# convert Height (cm to inch)
from csv import DictReader, DictWriter

def cm_to_inch(cm):
    return float(cm) *0.393701

with open("16.2.fighters.csv") as file:
    csv_reader = DictReader(file)
    fighters = list(csv_reader)

with open("16.2.1.fighters.csv", "w") as file:
    headers = ("Name", "Country", "Height") 
    csv_writer = DictWriter(file, fieldnames = headers)
    csv_writer.writeheader()
    for row in fighters:
        csv_writer.writerow({
            "Name" : row["Name"],
            "Country": row["Country"],
            "Height" : cm_to_inch(row["Height (in cm)"])
        }
        )