import pymongo  # which will connect py with mongodb

client= pymongo.MongoClient("mongodb://localhost:27017") # connectioon link 
db = client["practise_database"] # data base name 
collection = db["practise"] # database collection name [collections --> tables]

# with pipline comands inserting
# collection.insert_one( 
#         {
#             "name" : "asdfjklm",
#             "age":100,
#             "city":"Hyd"
#         }
# ) 

# collection.insert_many( [{
#     "name":"qweret",
#     "age":45,
#     "city":"HYD"
# },
# {
#     "name":"erwuoi",
#     "age":12,
#     "city":"HYD"
# }])

# collection.delete_one( {
    
#     "name":"erwuoi",
#     "age":12,
#     "city":"HYD"
# })


# collection.delete_many({
#     "$or": [
#         {"name": "asdfjklm", "age": 100, "city": "Hyd"},
#         {"name": "erwuoi", "age": 12, "city": "HYD"}
#     ]
# })

n = int(input())
for i in range(1,n+1):
    print("Student :",i)
    name = (input("Enter your name : "))
    age = (int(input("Enter age : ")))
    roll = (input("Enter roll_no : "))
    ph = (input("Enter your phone no: "))
    addr = (input("Enter address : "))
    collection.insert_one( {
        "Name" : name ,
        "Age" : age, 
        "Roll_No" : roll, 
        "Phone_no" : ph , 
        "Address" : addr
    })


