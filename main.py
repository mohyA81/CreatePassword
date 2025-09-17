#Refrence
import password.CreatPassword as MyPassword

# My Code
while True:
    userPasswordLength = int(input("Enter your Password Length :\n"))
    print(MyPassword.GeneratePassword(userPasswordLength))
    reply = input("Do You Want to Try Again? \n")
    if reply.lower() == "yes":
        continue
    elif reply.lower() == "no":
        break 