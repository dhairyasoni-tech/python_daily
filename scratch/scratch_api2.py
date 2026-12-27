import requests

username = input("Input Github username ")
url = "https://api.github.com/users/" + username   #username enter karne pe wo "dhairyaasoni-tech" aisa poora string add karega, just like how "20"+"10" = "2010" on day01.
response = requests.get(url)

if response.status_code == 200:  #IDEA 1 check status code
    data = response.json()
    #print("Login:", data["login"])
    #print("Public repos:", data["public_repos"])
    #print("Followers:", data["followers"])
    
    # IDEA 2 .get()
    print(data["bio"])
    print(data.get("bio"))
    print(data.get("nothing_here"))
    print(data.get("nothing_here", "N/A"))
else:
    print("Username not found. Status Code:", response.status_code)

    #prediction for idea 2             #Breaking - Delete else - empty
    #None                                        - '=' instead of '==' -SyntaxError: cannot assign to attribute here. Maybe you meant '==' instead of '='?
    #None
    #None
    # None, None
