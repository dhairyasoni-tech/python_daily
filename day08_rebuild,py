import requests
history = []

def check_profile():
    username = input("Enter Github username ")
    url = "https://api.github.com/users/" + username
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        name = data.get("name")
        bio = data.get("bio")
        location = data.get("location")
        if name == None:
            name = "Not set"
        if bio == None:
            bio = "Not Set"
        if location == None:     #Variation
            location = "Not set"
        print("Login:", data.get("login"))
        print("Name:", name)
        print("Bio:", bio)
        print("location:", location)
        print("Public repos:", data.get("public_repos") )
        print("Followers:", data.get("followers"))
        if username not in history:            # Here hamne in use kiya, lekin day 06 mein nahi, kyu??
            history.append(username)                                       # NOT IN TOH ,MERE LIYE NAYA HAI, YAHA FOR USE KYU NAHI KIYA??
    elif response.status_code == 404:
        print("User not found.")
    else:
        print("Error ", response.status_code)
def show_history():
    if len(history) == 0:
        print("No profile history")
    else:
        for username in history:
            print(username)
while True:
    print("1. Check a Github profile")
    print("2. Check profile history")
    print("3. Quit")
    choice = input("Enter choice ")
    if choice == "1":
        check_profile()
    elif choice == "2":
        show_history()
    elif choice == "3":
        print("Byeeeeeee")
        break
    else:
        print("Invalid choice.")
print("Program ended.")
    


    

