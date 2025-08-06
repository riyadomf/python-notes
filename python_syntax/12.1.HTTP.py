#Full process
""" 
1)DNS lookup  (url is turned into ip address)
        #REQUEST-RESPONSE cycle
2)client makes a REQUEST to a server     
3)server processes the REQUEST 
4)server issues a RESPONSE

"""




#REQUEST-RESPONSE cycle:
"""  
client --------(GET)---------------->  server
client <-------(200 OK)--------------  server
                (html)
"""




#HTTP HEADERS
"""           
Request Headers:

Accept        -  Acceptable content types for responses( html, json , xml)
Cache-Control -  specify caching behavior
User-Agent    -  Information about the software used to make the request


Response Headers: 

Access-Control-Allow-Origin -  specify domains that can make requests
Allowed                     -  HTTP verbs that are allowed in requests
"""


#Response Status Codes ( 3 digit numbers where 1st digit determines the category) 
"""
2xx    - Success           (200 OK)
3xx    - Redirect          (google.com  to www.google.com)
4xx    - Client Error      
5xx    - Server Error

"""





#HTTP Verbs
"""
GET:
    Useful for retrieving string
    Data passed in query string
    Should have no side-effects
    Can be cached
    Can be bookmarked


POST:
    Useful for writing data
    Data passed in request body
    Can have side-effects
    Not cached
    Can't be bookmarked
""" 


# API : Application programming interface
""" 
Allows us to get data from another application without needing to understand 
       how the application works.
Can often send data back in different formats (JSON, XML)
Example of companies with APIs: Github, Spotify, Google    
"""




# requests module
import requests

"""Lets us make HTTP requests from our python code!
   Useful for web scraping / crawling, grabbing data from 
   other APIs(we could get simplified JSON/XML from giant block of html)....
   
   We will make request to webpage. Get the response in json(string) . 
   turn it into json(dict) and then manipulate the data.
"""





####requests.get(url)
"""
res = requests.get("https://news.ycombinator.com/")
print(res.status_code)         #status code
print(res.ok)                  #status
res.headers   
print(res.text)                #html of the webpage we requested
"""


"""
url = "https://www.google.com"
error_url = "https://www.google.com/sauna"

res = requests.get(url)
error_res = requests.get(error_url)

print(f"Your request to {url} came back with status code {res.status_code}.")
  
print(f"Your request to {error_url} came back with status code {error_res.status_code}.")
"""



##requests.get(url, headers)   : without headers we get html. we can get json by headers #################
"""
res = requests.get(
    "https://www.example.com",
    headers = {                       #Headers dict
        "header1" : "value1",     
        "header2" : "value2"
    }
)

""" 


url = "https://icanhazdadjoke.com/"
#res = requests.get(url, headers = {"Accept":"text/plain"})     
# "text/html" for html, "text/plain" for plain 
# it's possible to get the text plain because the website's API supports that.



res = requests.get(url, headers = {"Accept":"application/json"}) 
#"application/json"    returns json as string data type

#print(res.text)      # return json as string data type

#print(res.json())    # response.json() method turns that string into json as python dict data type.


#print(res.json()["joke"])
#print(f"Status: {res.json()['status']}")







#### requests(url, headers, params)   . params : Query string that comes after (?). 
""" 
Query string is a way to pass data to the server as part of a GET request.
https://www.example.com/?key1=value1&key2=value2    #base_url?key1=value1&key2=value2
prefereable way:
requests.get(
    url,
    headers = {},
    params = {
        "key1" : "value1",
        "key2" : "value2"
    }
)

"""

url = "https://icanhazdadjoke.com/search"

res = requests.get(
    url,
    headers = {"Accept" : "application/json"},
    params = {"term" : "language","limit": 1}
).json()

data  = res["results"][0]['joke']
print(data)






