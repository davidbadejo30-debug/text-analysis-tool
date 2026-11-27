import random
import string


def generate_username():
    return ["".join(random.choice(string.ascii_letters + string.digits) for _ in range(10))]


def welcomeUser():
    print("\nWelcome to the text analysis tool, i will mine and analyze a body of text from a file you give me!")
    

def getUsername():
    usernameFromInput = input("\nTo begin, please enter your username:\n")
    
    if len(usernameFromInput) < 5 or not usernameFromInput.isidentifier():
        return usernameFromInput

        print("Your username must be 5 characters long, alphanumeric only (a-z/A-Z/0-9), have no spaces and cannot start with a number!")
        print("Assigning new username: " + usernameFromInput)
        
    return usernameFromInput


def greetUser(name):
    print("Hello, " + name)

welcomeUser()
username = getUsername()
greetUser(username)
