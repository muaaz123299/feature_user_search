import requests
import json
url="https://dummyjson.com/users/1"
response=requests.get(url)
data=response.json()
print(data)
print(data["firstName"])
print(data["lastName"])
print(data["age"])
print(data["email"])
with open("user.json","w")as file:
    json.dump(data,file,indent=4)