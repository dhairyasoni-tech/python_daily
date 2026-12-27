#DAY08 CALLIING APIs
#Block 1
#import requests
#url = "https://api.github.com/users/dhairyasoni-tech" #If username doosera - status code - 404 not found error (world famous), Key error login. 
#response = requests.get(url)
#print(response.status_code)
#data = response.json()
#print(type(data))
##print(data["login"])
#print(data["public_repos"]) 

#Prediction - status code = 200 (Ok)
             # data type - dict
             # dhairyasoni-tech
             # 1

#understad the data dictionary created. 
import requests
url = "https://api.github.com/users/dhairyasoni-tech"
response = requests.get(url)
print(response.status_code)
data = response.json()
print(type(response.text))
print(type(response.json()))
print(len(data))

for key, value in data.items():
    print(key,"->",value)

#Prediction - text type (string)
            # dictionary class
            # Number of pairs in the dictionary
            # For loop just presents the data