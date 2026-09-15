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
    singleUser = myCollection.find_one_and_delete({"_id":ObjectId(userId)})
    print(singleUser)
    

getSpecificUserData("6aa0f74bb5a8152f8f0ce191")



