import requests
import json

try:
    with open("github_history.json", "r") as f:
        history = json.load(f)
except FileNotFoundError:
    history = []
except json.JSONDecodeError:
    history = []
def save_history():
    with open("github_history.json", "w") as f:
        json.dump(history, f)
def search_profile():
    username = input("Enter Github username.")
    url = "https://api.github.com/users/" + username
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            login = data.get("login")
            name = data.get("name")
            bio = data.get("bio")
            location = data.get("location")
            if name == None:
                name = "Not set"
            if bio == None:
                bio = "Not set"
            if location == None:
                location = "Not set"
            print("Login", login) # Am slightly confused if this works for both Octocat and octocat
            profile = {"Login":login,"Name":name,"Bio":bio,"Location":location}
            found = False
            for profile_items in history:
                if profile_items["Login"] == login:  #Slighlty cheated in this, glanced over the scratch file for this if statement (SLIGHTLY)
                    found = True
                    break
            if found == False:
                history.append(profile)
                save_history()
        elif response.status_code == 404:
            print("User not found.")
        else:
            print("Error:", response.status_code)
    except requests.exceptions.Timeout:
        print("The request took too long.")
    except requests.exceptions.ConnectionError:
        print("Check URL/Internet connection again.")
    except requests.exceptions.RequestException as e:
        print("Network Error:", e)  #Forgot as e waala, directly wrote both times.
def clear_history():
    history.clear()
    save_history() #FORGOT THAT NEED TO SAVE THE HISTORY , corrected after comparing with old code.
    print("History is cleared.")
def search_history():
    if len(history) == 0:
        print("History is empty.")
    else:
        for account in history:
            print("\n")
            for key, value in account.items():        #Thought about making this less messier
                print(key," -> ",value, ) 
            print("\n")                #Saw from the sratch notes of day 5 i guess should work.
while True:
    print("1. Check a Github profile")
    print("2. Check profile search history")
    print("3. Clear history")
    print("4. Quit")
    choice = input("Enter choice: ")
    if choice == "1":
        search_profile()
    elif choice == "2":
        search_history()
    elif choice == "3":
        clear_history()
    elif choice == "4":
        print("Byeeeeeeee")
        break
    else:
        print("Invalid choice.")
print("Program has ended.")

