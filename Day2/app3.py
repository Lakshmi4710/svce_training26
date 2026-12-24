results = ["PASS", "FAIL", "PASS", "PASS"]
results.append("FAIL")
print(len(results), results.count("FAIL"))
 
parts = "TC_LOGIN_007".split("_")
print(parts, parts[1])
 
env = ("staging", "Chrome", 120) # tuple
env[0] = "prod"