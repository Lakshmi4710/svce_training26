# import req modules
import json

# Create Data 
test_cases = [
  {
  "id":"TC_001",
  "title": "Verify login success",
  "preconditions":"Chrome Browser",
  "steps": "open-click-insert-check",
  "expected":"Login Success"
},
{
  "id":"TC_001",
  "title": "Verify login success",
  "preconditions":"Chrome Browser",
  "steps": "open-click-insert-check",
  "expected":"Login Success"
},
{
  "id":"TC_001",
  "title": "Verify login success",
  "preconditions":"Chrome Browser",
  "steps": "open-click-insert-check",
  "expected":"Login Success"
},
{
  "id":"TC_001",
  "title": "Verify login success",
  "preconditions":"Chrome Browser",
  "steps": "open-click-insert-check",
  "expected":"Login Success"
}
]

# Store data in JSON file
with open("test.json","w") as f:
  json.dump(test_cases, f, indent="")

print("Data saved!")

# Load the data from the file
with open("test.json", "r") as f:
  loaded_data = json.load(f)

# display all the data.
print("ID : ", loaded_data[0]["id"])
print("Title : ", loaded_data[0]["title"])
print("COmplete : ", loaded_data[3])