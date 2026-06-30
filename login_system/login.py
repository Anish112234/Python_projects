#To genarate random username based on name
name=input("Enter Your name")
username_length=len(name)
print(name+str(username_length)+"@gmail.com")    


#store user(email and pass)

user = {
    "anish@gmail.com":"1234",
    "jona@gmail.com": "1234"
}

print("=====Login System====")

email=input("Enter Your Email......:")
password  =input("Enter Your Pass.......:")

if email in user:
    if user[email]==password:#to check emaiil and pass based on user class using conditional statements
        print("Logon Sucessful")
        print("Welcome,",email)

    else:
        print("Incorrect password")
else:
    print("email is not found")              

