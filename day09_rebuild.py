import requests
import json
try:
    with open("github_history.json", "r") as f:
        history = json.load(f)
except FileNotFoundError: #whenever two errors run the exact same fallback, Python also lets you write except (FileNotFoundError, json.JSONDecodeError): on one line
    history = []
except json.JSONDecodeError:
    history = []
def save_history():
    with open("github_history.json", "w") as f:
        json.dump(history, f)
def search_profile():
    username = input("Enter Github username:")
    url = "https://api.github.com/users/" + username
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:        
            data = response.json()
            name = data.get("name")
            bio = data.get("bio")
            location = data.get("location")
            login = data.get("login")               
            if name is None:
                name = "Not set"
            if bio is None:
                bio = "Not set"
            if location is None:
                location = "Not set"  
            profile = {"Name":name, "Bio":bio, "Location":location, "Login":login} 
            found = False         
            for profile_item in history:
                if profile_item["Login"] == login:
                    found = True
                    break
            if found == False:
                history.append(profile)
                save_history()         
            print("login:", login) # Actually CAN use Login = data.get("login") because is can never be null in a github account.
            print("Name:", name)   # don't use data.get for printing because of the null factor
            print("Bio:", bio)
            print("Location:", location)
            #if login not in history:  # Added this myself 
            #    history.append(login) 
        elif response.status_code == 404:
                print("User not found.")
        else:
            print("Error ", response.status_code)
    except requests.exceptions.Timeout:
        print("The request took too long.")
    except requests.exceptions.ConnectionError:
        print("Check URL/Internet connection again.")
    except requests.exceptions.RequestException as e:
        print("Network Error ", e) 
def show_history():
    if len(history) == 0:
        print("No user profiles searched yet.")
    else:
        for profile in history:
            print("Name->", profile["Name"], "\nLogin->", profile["Login"], "\nBio->", profile["Bio"], "\nLocation->", profile["Location"])
def clear_history():
    history.clear()
    save_history()
    print("History cleared")
while True:
    print("1. Check Github Profile")
    print("2. Check profile search history")
    print("3. Clear History")
    print("4. Quit")
    choice = input("Enter choice ")
    if choice == "1":
        search_profile()
    elif choice == "2":
        show_history()
    elif choice == "3":
        clear_history()
    elif choice == "4":
        print("BYEEEE")
        break
    else:
        print("Invalid Choice.")
print("Program has ended.")    

            
