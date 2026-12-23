import json

# Q1. Update Bob's marks to 80

with open('01_Json_files/student.json', 'r') as f:
    content = json.load(f)

for student in content:
    if student["name"] == "Bob":
        student["marks"] = 80

with open('01_Json_files/student.json', 'w') as f:
    json.dump(content, f, indent=4)

print(content)


# Q2. Student Management System

# 1. Display all students

def show_students():
    for student in content:
        print(student)


# 2. Add a new student

def add_student():
    name = input("Student name: ")
    marks = int(input("Student marks: "))

    new_student = {"name": name, "marks": marks}
    content.append(new_student)

    with open('01_Json_files/student.json', 'w') as f:
        json.dump(content, f, indent=4)

    print("Student added")


# 3. Search for a student by name

def search_student():
    name = input("Student name: ")

    for student in content:
        if student["name"] == name:
            print(student)
            return

    print("Student not found")


# 4. Update a student's marks

def update_marks():
    name = input("Enter student name: ")
    updated_marks = int(input("New marks: "))

    for student in content:
        if student["name"] == name:
            student["marks"] = updated_marks

            with open('01_Json_files/student.json', 'w') as f:
                json.dump(content, f, indent=4)

            print("Marks updated")
            return

    print("Student not found")


# Q3. Personal Book Collection

# 1. Add a new book

def add_book():
    with open('01_Json_files/books.json', 'r') as f:
        content = json.load(f)

    title = input("Book title: ")
    author = input("Author: ")
    year = int(input("Publication year: "))

    new_book = {
        "title": title,
        "author": author,
        "year": year,
        "read": False
    }

    content.append(new_book)

    with open('01_Json_files/books.json', 'w') as f:
        json.dump(content, f, indent=4)

    print("Book added")


# 2. Display all saved books

def show_books():
    with open('01_Json_files/books.json', 'r') as f:
        content = json.load(f)

    for book in content:
        print(book)


# 3. Search for a book by title

def search_book():
    with open('01_Json_files/books.json', 'r') as f:
        content = json.load(f)

    title = input("Enter book title: ")

    for book in content:
        if book["title"].lower() == title.lower():
            print(book)
            return

    print("Book not found")


# 4. Mark a book as read

def mark_as_read():
    with open('01_Json_files/books.json', 'r') as f:
        content = json.load(f)

    title = input("Enter book title: ")

    for book in content:
        if book["title"].lower() == title.lower():
            book["read"] = True

            with open('01_Json_files/books.json', 'w') as f:
                json.dump(content, f, indent=4)

            print("Book marked as read")
            return

    print("Book not found")


# 5. Bonus: Delete a book

def delete_book():
    with open('01_Json_files/books.json', 'r') as f:
        content = json.load(f)

    title = input("Enter book title: ")

    for book in content:
        if book["title"].lower() == title.lower():
            content.remove(book)

            with open('01_Json_files/books.json', 'w') as f:
                json.dump(content, f, indent=4)

            print("Book deleted")
            return

    print("Book not found")


# Test your functions
# Uncomment whichever function you want to run.

# show_students()
# add_student()
# search_student()
# update_marks()

# add_book()
# show_books()
# search_book()
# mark_as_read()
# delete_book()