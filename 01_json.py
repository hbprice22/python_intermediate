# x = {
#     "Hello": 45, 
#     true: false, 
#   'world': None/null
# }

import json # module/library 
# student = {
#     'name': 'Alice', 
#     'age': 20, 
#     'marks': 45, 
#     'fruit': None, 
#     'present': False 
# }

# with open('student.json', 'w') as f: # f is a file pointer 
#     json.dump(student, f, indent=4) # dump -> write, load -> read 


# student = {
#     'name': 'Alice', 
#     'age': 20, 
#     'marks': 45, 
#     'fruit': None, 
#     'present': False 
# }

# json_text = json.dumps(student, indent=4) # dumps -> write to string 
# print(json_text)
# print(type(json_text))


# dump -> converting dict to json format 

# load -> json file to python dict 
# loads -> json str to python dict 


# with open('student.json', 'r') as f: 
#     content = json.load(f) 

# print(content) 
# print(content['name'])


# data = '{"name": "Alice", "Present": true, "Something": null}' 
# student = json.loads(data) 
# print(student) 


# Q. add a new student into the student.json 

# student = {
#     'name': 'Charlie', 
#     'marks': 90
# }

# with open('student.json', 'r') as f: 
#     content = json.load(f) 

# present = False # assuming student is not present/FLAG 
# for s in content: # every student 
#     if s['name'] == student['name']:
#         present = True  

# if not present: # present == False 
#     content.append(student) 

# with open('student.json', 'w') as f: 
#     json.dump(content, f, indent=4) 


# Q update Bob's marks to 80 