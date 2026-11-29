import random
import string

password = {}

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pssword = line.strip().split()
            password[website] = pssword

except:
    pass


def generate_pass():
    char = string.ascii_letters + string.digits + "!@#$%~&*><-"
    password = "".join(random.choice(char) for _ in range(12))
    return password


while True:
    print("1. Add Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")
    # 1. <== Add Password
    if choice == "1":
        web_app = input("Enter name of Website / App: ")
        pswd = input("Enter the password: ")
        password[web_app] = pswd

        with open("password.txt", "a") as file:
            file.write(f"{web_app} : {pswd}\n")
    # 2. <== View Password
    elif choice == "2":
        web_app = input("Enter the name of Website / Application: ")

        if web_app not in password:
            print("No password")
        else:
            for web_app, pswd in password.items():
                web_app = password[pswd]
                print(web_app, ":", pswd)
    elif choice == "3":
        print("Generated: ", generate_pass())
    elif choice == "4":
        print("Exiting!")
        break
    else:
        print("Invalid input")

# Not fully made, just for practice
