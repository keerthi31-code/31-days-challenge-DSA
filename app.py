import requests
response=requests.get("https://httpbin.org/get")
print(response.status_code)
print(response.text)

#handling the response
import requests
response=requests.get("https://jsonplaceholder.typicode.com/posts/6")
if response.status_code==200:
    data=response.json()
    print(data)
    print("userid:",data["userId"])
    print("title:",data["title"])
else:
    print("Error:",response.status_code)

import requests

try:

    response=requests.get("https://jsonplaceholder.typicode.com/posts/6")
    response.raise_for_status()
    print(response.json())
except Exception as e:
    print("Error:",e)
