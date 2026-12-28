import requests
history = []
def check_user():
    username = input("Enter Github username ")
    url = "https://api.github.com/users/" + username
    try:
        response = requests.get(url, timeout=5)        
        if response.status_code == 200:
            data = response.json()
            name = data.get("name")
            bio = data.get("bio")
            location = data.get("location")
            if name is None:
                name = "Not set"
            if bio is None:
                bio = "Not set"
            if location is None:
                location = "Not set"
            print("Login:", data.get("login"))
            print("Name:", name)
            print("Bio:", bio)
            print("Location:", location)
            print("Public repos:", data.get("public_repos"))
            print("Followers:", data.get("followers"))
            if username not in history:       #a real sneaky bug still hiding in your code right now!—typing octocat and then Octocat (capital O). 
                            #GitHub ignores uppercase/lowercase so both return 200, and Python treats "Octocat" as different from "octocat", 
                            #so your list would save both! (Easy future fix: .lower(), or appending data.get("login") instead of raw username.)
                history.append(data.get("login"))
        elif response.status_code == 404:
            print("User not found.")
        else:
            print("Error:", response.status_code)
    except requests.exceptions.Timeout:
        print("Server took too long.")
    except requests.exceptions.ConnectionError:
        print("Check URL/Internet Connection")
    except requests.exceptions.RequestException as e:
        print("Network Error ", e)
def show_history():
    if len(history) == 0:
        print("No profiles searched yet.")
    else:
        for username in history:   
            print(username)
while True:
    print("1. Check Github profile")
    print("2. Show search history")
    print("3. Quit")
    choice = input("Enter choice ")
    if choice == "1":
        check_user()
    elif choice == "2":
        show_history()
    elif choice == "3":
        print("Byeeeeee")
        break
    else:
        print("Invalid choice: ")
print("Program has ended. ")

        

        