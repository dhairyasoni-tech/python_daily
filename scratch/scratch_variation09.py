#**DAY09 Variation understand.**
#BEFORE
#name = None
##profile = {"Name":name} #Hence, dictionary profile saves name as None here.
##if name is None:
#    name = "Not set"   #Now changing the variable name does NOT change his value in the DICT. profile.
#print("name:", name)
#print("profile:", profile)
#After - 
#name = None
##if name is None:
#    name = "Not set"
#profile = {"Name":name}
#print("name:", name)
#print("profile:", profile)

#S-2 Found FALSE
#for loop - looks for every profile in dictionary, can't decide on itself if add or not, so use found.
# set found = false (No proflies matched as not profiles searched yet) outside loop
# Ye loop ke bahar pehle. then inside the loop, agar profile match hoti hai, (login match hota hai basically) toh found = true, and then break.
# Now if found = false, matlab no profiles same = then add (append) kardo usko history mein.
#history = [{"Login":"octocat"},{"Login":"torvalds"}] #if history = [], loop NEVER runs at all.
#login = "zzz" #userinput
##for profile_item in history:
 #   if profile_item["Login"] == login:
#        found = True
#        break
#if found == False:
#    history.append({"Login":login})
#print(history)

