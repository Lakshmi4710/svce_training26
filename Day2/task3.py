results = ["PASS", "FAIL", "FAIL", "PASS","FAIL", "PASS"]
print(f"Total Pass cases: {results.count("PASS")}")
print(f"Pass Percentage: {(results.count("PASS")/6)*100}%")