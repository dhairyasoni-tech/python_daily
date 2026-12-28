import requests

url = "https://api.githubb.com/users/octocat"        #NameResolutionError - DNS found but not adress found for githubB.
try:
    response = requests.get(url, timeout=5)    #Timeout very less - ConnectTimeoutError-
    print("Status:", response.status_code)
except requests.exceptions.Timeout:
    print("Server took too Long.")
except requests.exceptions.ConnectionError:
    print("Check URL/Internet connection.")
except requests.exceptions.RequestException as e:
    print("Network Problem ", e)


#Another with wifi off for 10s. Same error - But this time DNS server not found.