
import streamlit as st 
import pymongo 
import requests
# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["practise_database"]
collection = db["practise"]

# Insert multiple student records
n = int(input("How many students? "))
for i in range(1, n + 1):
    print(f"\nStudent {i}")
    name = input("Enter your name: ")
    age = (input("Enter age: "))
    roll = input("Enter roll no: ")
    ph = input("Enter your phone no: ")
    addr = input("Enter address: ")

    collection.insert_one({
        "Name": name,
        "Age": age,
        "Roll_No": roll,
        "Phone_no": ph,
        "Address": addr
    })

# Update a student's age
collection.find()

new_age = int(input("Enter the new age: "))
name_known = input("Enter name : ")

result = collection.update_one({ "Name": name_known},{"$set": {"Age": new_age}})
if result.matched_count > 0 and result.modified_count > 0:
    print(result)
elif result.matched_count > 0:
    print("Document matched, but already had same data.")
else:
    print("No document matched.")
print(result)



