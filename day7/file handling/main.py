#import required modules
import json

#create Data
test_cases = [
    {
    "id":"TC_001",
    "title":"Verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login success"
},
{
    "id":"TC_002",
    "title":"Verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login success"
},
{
    "id":"TC_003",
    "title":"Verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login success"
}
]

#Store the data in JSON file
with open("test.json","w") as f:
    json.dump(test_cases,f, indent="")

print("Data Saved Sucessfully!")

#Load the data from the file
with open("test.json","r") as f:
    loaded_data = json.load(f)

    #Display all the data
print("ID: ",loaded_data[0]["id"])
print("TITLE: ",loaded_data[0]["title"])
print("COMPLETE: ",loaded_data[2])