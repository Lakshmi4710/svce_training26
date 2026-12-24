dataset = [
  {"uid":"admin", "upass": "admin123"},
  {"uid":"admin", "upass": "asdfj"},
  {"uid":"rahul", "upass": "admin123"},
]
# login function
# create a list of dict having ur test case data set


for record in dataset:
  userID = record['uid']
  userPass = record['upass']
  if userID == "admin" or userPass == "admin123":
    print ("PASS")
  else:
    print("FAIL")
    