try:
 student={"name": "sakshi", "age": 20, "grade": "A"}
 print(student["city"])  # This will raise a KeyError since "city" is not a key in the dictionary


except KeyError:
 print("Key not found in the dictionary")


