class User:
    __password = "Daksh36530@$$$$"

    def __init__(self, name, email, username):
        self.name = name
        self.email = email
        self.username = username

    def get___password(self):
        return self.__password

    def set_password(self):
        oldpassword = input("Enter your old password : ")
        if oldpassword == self.__password:
            newpassword = input("Enter your new password : ")
            self.__password = newpassword

        else:
            print("Please enter the correct password : ")

Daksh = User("Daksh", "Daksh@gmail.com", "Daksh36530@$$$$")

print(Daksh.username)

Kani = User("Kani", "Kanigmail@com", "Kaniismyteacher:]")

print(Daksh.email)
print(Kani.email)
#Impossible to access hidden variable/atribute directly
# print(Daksh.password)

print(Daksh.get___password())