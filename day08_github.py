import requests
history = []
def check_user():
    #First ask for input and add with url
    username = input("Enter Github username ")
    url = "https://api.github.com/users/" + username
    # STEP 1 Ab wo call karega toh kaise?? toh requests.get(url) se wo aapka menu maagega through the kitchen which is requests.requests delivery app/waiter hai, aur GitHub ka server kitchen hai.
    response = requests.get(url)

    if response.status_code == 200: #Error when data line not written under if - AttributeError): Error padho: 'Response' object has no attribute 'get'. response abhi bhi band parcel hai, dictionary nahi—aur .get() sirf dictionary ka method hai.
       # STEP 2-  Now set up name and bio - ki answer mein none ki jagah not set de. First save name and bio as variables
        data = response.json()
        name = data.get("name")  # Stored as variable so we can check if the keys name and bio have any value. the key "name" has value set as
                                 # the variable 'name' , and the same with bio.
        bio = data.get("bio")
        if name in None:     ##** NAME == NONE ALSO WORKS!!!!    # Notice why data.get("bio", "Not set") alone won't fix your profile here, Block 2 catch strikes again! 
                 #Because "bio" exists with null, .get() returns None instead of the fallback, which is why we need the if bio == None: check.
            name = "Not set" 
        if bio in None:
            bio = "Not set"    
        print("Login:", data.get("login"))
        print("Name:", name)  #name = "Not set" only changes that variable name—it does not touch the data dictionary. Inside data, "name" and "bio" are still None. name = jo kiya, wo srif copy karta hai None data ko.
        print("Bio:", bio)
        print("Public repos:", data.get("public_repos"))
        print("Followers:", data.get("followers"))
        history.append(username)
    elif response.status_code == 404:
        print("User not found")
    else:
        print("Something went wrong. Status code:", response.status_code)
#1st check of check user function - 
#check_user() , these were the tests for step 1 and 2.
#print("History:", history)
#STEP3 - Add show_history(), remove the temporary test lines at the bottom, and wrap both functions inside a while True: menu.
def show_history():
    if len(history) == 0:
        print("No users checked yet.")
    else:
        for username in history:
            print(username)
while True:
    print("1. Check a Github profile")
    print("2. Show checked history")
    print("3. Quit")
    choice = input("Enter choice ")
    if choice == "1":
        check_user()
    elif choice == "2":
        show_history()
    elif choice == "3":
        print("Byeeeee")
        break
    else:
        print("Invalid choice")
print("Program has ended.")

        

