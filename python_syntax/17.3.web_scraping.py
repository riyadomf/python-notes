## SCRAPING ######################
""" 
If a website has no API then we can't fetch json data.
    so we use web scraping to fetch data from html.
Steps: download data(requests), extract data(BeautifulSoup), do something(csv maybe) with it.
BeautifulSoup lets us navigate through HTML with python
    but it doesn't download  Html. for this we use requests module

"""


#We use BeautifulSoup from bs4 module 

"""
By requests module we get html as string        : html_string
Then BeautifulSoup parses html from html_string : BeautifulSoup(html_string, "html.parser") 
BeautifulSoup parses the html and turns each individual tag into its own object
    and puts them all together in main(returned object)
Once parsed there's several ways to navigate through it:   
    ->using find     - returns one matching tag, using find_all - returns a list of matching tags
        --->by Tag Name, by id = " ",  by class_ = " ",  by attrs = {" " : " "} 
    
    ->Navigating through CSS select()):
        ->select     -  returns a list of elements matching a CSS selector 

"""

## navigating with find(), find_all() ################

#we are using a pseudo html
html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" class = "special">
  <title>First HTML Page</title>
</head>
<body>
  <div id="first">
    <h3 data-example="yes">hi</h3>
    <p>more text.</p>
  </div>
  <ol>
    <li class="special super-special">This list item is special.</li>   #li element has 2 class
    <li>This list item is not special.</li>
    <li class="special">This list item is also special.</li>
  </ol>
  <div data-example="yes">bye</div>
</body>
</html>
"""

from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser") #soup looks same as the html but 
                                            #it's an instance of BeautifulSoup class


#by Tag   : soup.find_all("div", class_ = "something")     -> find all div tag with class = "something"
print(soup)
print(type(soup))               

print(soup.body.div)
print(soup.find("div"))   
d = soup.find_all("div")     #list of objects(tags) that contains "div"

d = soup.find_all("li", class_ = "special")       #find specific tag with specific class
d = soup.find_all("meta", attrs = {"charset" = "UTF-8"}) # find specific tag with specific attribute

d = soup.div                 #we can directly use the div tag instead of find() to access the first div


#by id =" " and class_ = " "
d = soup.find(id = "first")
d = soup.find_all(class_ = "special")      #class is a keyword in python, so BeautifulSoup uses class_
print(d)



#by attribute:   attrs = {" " : " "}
d = soup.find_all(attrs = {"data-example": "yes" })
print(d)








## Navigating with CSS select() ############

#by tag
soup = BeautifulSoup(html, "html.parser")
d = soup.select("div")

 
#by id(#) and class(.) 

d = soup.select("#first")
print(d)
print(d[0])

d = soup.select(".special")
print(d)


#by attribute: []
d = soup.select("[data-example]")
print(d)








### extracting data from element ###############
"""
Navigating with find(), find_all() and select() returns element.

text/ get_text() : returns the inner text in an element
name       : returns tag names in an element
attrs      : returns dictionary of attributes in an element
[key]      : we can get the dict value by typing [key]

"""

#
el = soup.select(".special")[0]
print(el)
print(el.get_text())


#
for el in soup.select(".special"):
  print(el.name)

#
for el in soup.select(".special"):
  print(el.name)
  print(el.attrs)

#
el = soup.find("h3")["data-example"]    
print(el)

el = soup.select("h3")[0]["data-example"]    #select returns list so we need to specify 0th element
print(el)









### Navigating an element in terms of other element ##########################
"""
via tag(attributes):
  contents                       : returns a list of contents of that element(newline too)
  parent                         : returns the parent
  next_sibling / next_siblings   : returns the next sibling and it counts newline as a sibling too
  previous_sibling / previous_siblings

via searching(method):             ignores newline and we can search with keyword
  find_parent() / find_parents()
  find_next_sibling(class_ = "special") / find_next_siblings()  :finds the next sibling with the given searchkey
                                                              ignoring newline
  find_previous_sibling() / find_previous_siblings()

"""
#attribute
d = soup.body.contents
d = soup.body.contents[1]             #0th index has newline .
d = soup.body.contents[1].contents    # contents of contents

d = soup.body.contents[1].next_sibling
d = soup.find(class_ = "super-special").parent.parent


#method
d = soup.find(id = "first").find_next_sibling()


d = soup.select("[data-example]")[1].find_previous_sibling()

d = soup.find(class_ = "super-special").find_next_sibling(class_ = "special")

d = soup.find("h3").find_parent()

d = soup.find("h3").find_parent("html")   #finds the parent with "html"


print(d)  






#### cheat sheet ###############
""" 
useful attribute:  text, name, attrs, contents
"""