data = "REQ-03,REQ-04,REQ-05"

req_ids = data.split(",")

for position, req_id in enumerate(req_ids, start=1):
    print(f"Position {position}: {req_id}")
