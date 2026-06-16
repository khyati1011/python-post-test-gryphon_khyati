import requests
import json
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    if response.status_code == 200:
        users = response.json()
        for user in users:
            print("name:", user["name"])
            print("email:", user["email"])
            print("phone:", user["phone"])
            print("_"*30)
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)
        print("total users:", len(users))
    else:
         print(  "failed to fetch data" )
except Exception as e:
    print("error:",e)