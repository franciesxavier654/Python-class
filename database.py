from pymongo import MongoClient
from bson import ObjectId

mongoURL = MongoClient("mongodb+srv://xavier:xavier123@cluster0.p0p3ape.mongodb.net/?appName=Cluster0")

myDB = mongoURL["python-project"]

myCollection = myDB["register"]

userData = {
    "name":"durai",
    "age":10,
    "mobile":905839453,
    "address":"no:7,aaa street",
    "isActive":True
}

def createUser(user):
    data = myCollection.insert_one(user)
    print("Data created successfully...")

#createUser(userData)

studentsData = [
    {
        "name":"aaa",
        "age":7,
        "mobile":947354395,
        "address":"no:2,bjhgdfjdg"

        },
       {
        "name":"bbb",
        "age":3,
        "mobile":8753845637,
        "address":"no:69,bjhgdfjdg"

        }

    ]

def createMultipleUser(sData):
    data = myCollection.insert_many(sData)
    print("data created successfully....")

# createMultipleUser(studentsData)


# get all

def getAllUserData():
    userData = myCollection.find()
    for i in userData:
        print(i)

##getAllUserData()


def getSpecificUserData(userId):
    print(userId)
    singleUser = myCollection.find_one({"_id":ObjectId(userId)})
    print(singleUser)
    
##getSpecificUserData("6aa0f74bb5a8152f8f0ce191")

def deleteUserData(userId):
    userrecord = myCollection.find_one_and_delete({"_id":ObjectId(userId)})
    print("user deleted successfully")

##deleteUserData("6aa0f65349a4a1edad86e0ac")

updateName = input("Enter your name to update: ")
updatedData = {
    "name": updateName
    }



##from pymongo import MongoClient, ReturnDocument
##from pymongo.errors import DuplicateKeyError
##from bson import ObjectId
##from datetime import date
##from bson import objectid
##
##today_date = date.today().strftime("%d-%m-%Y")
##
##mongoURL = MongoClient("mongodb+srv://Reethika:Reethi2008@cluster0.n770ygg.mongodb.net/?appName=Cluster0")
##myDB = mongoURL["Project"]
##my_user = myDB["User collection"]
##
##
### # Task 1 - Add User
##def add_user():
##    name = input("Enter your name: ")
##    email = input("Enter your email: ")
##    password = input("Enter your password: ")
##    color = int(input("Enter your number: "))
##    address = input("Enter your address: ")
##
##    user = {
##        "Name": name,
##        "email": email,
##        "password": password,
##        "CreatedAT": today_date,
##        "color": color,
##        "Address": address
##    }
##
##    try:
##        my_user.insert_one(user)
##        print("User added successfully!")
##
##    except DuplicateKeyError:
##        print("Email already exists!")
##
##    except ValueError:
##        print("Please enter your number")
##
##
### Task 2 - Check Email & Password
##def check_email_pword():
##    mail = input("Enter your email: ")
##    pword = input("Enter your password: ")
##
##    user = my_user.find_one({
##        "email": mail,
##        "password": pword
##    })
##
##    if user:
##        print("Correct password and email ✔")
##    else:
##        print("Incorrect email or password 👎")
##
##
### Task 3 - Get All Users
##def get_all_users():
##    users = my_user.find()
##
##    for user in users:
##        print(user)
##
##
### Task 4 - Get One User
##def get_one_user():
##    proId = input("Enter your ObjectID: ")
##
##    try:
##        userget = my_user.find_one({
##            "_id": ObjectId(proId)
##        })
##
##        if userget:
##            print(userget)
##        else:
##            print("User not found")
##
##    except Exception:
##        print("Invalid ObjectID")
##
##
### Task 5 - Update User
##def update_data():
##    try:
##        oldcolour = int(input("Enter your old color : "))
##        newcolour = int(input("Enter your new color : "))
##
##        data = my_user.find_one_and_update(
##            {"color": oldcolour},
##            {"$set": {"color": newcolour}},
##            return_document=ReturnDocument.AFTER
##        )
##
##        if data:
##            print("Updated successfully")
##            print(data)
##        else:
##            print("User not found")
##
##    except ValueError:
##        print("Please enter valid numbers")
##
##
### Task 6 - Delete User
##def delete_user():
##    objid = input("Enter your ObjectID: ")
##
##    try:
##        result = my_user.find_one_and_delete({
##            "_id": ObjectId(objid)
##        })
##
##        if result:
##            print("Deleted successfully")
##        else:
##            print("User not found")
##
##    except Exception:
##        print("Invalid ObjectID")
##
##
### Main menu
##def user_main():
##
##    while True:
##
##        print("\nHI 😊")
##        print("Welcome to User collection")
##        print("1. sign up")
##        print("2. Log in ")
##        print("3. Get All Users")
##        print("4. Get One User")
##        print("5. Update User")
##        print("6. Delete User")
##        print("7. Exit")
##
##        choice = input("Enter your choice: ")
##
##        match choice:
##
##            case "1":
##                print("Come on Lets create a account")
##                add_user()
##                print("Signed in successfully 😀")
##
##            case "2":
##                check_email_pword()
##                
##
##            case "3":
##                get_all_users()
##
##            case "4":
##                get_one_user()
##
##            case "5":
##                update_data()
##
##            case "6":
##                delete_user()
##
##            case "7":
##                print("Thank You")
##                break
##
##            case _:
##                print("Invalid choice")
##
##
##user_main()


    

