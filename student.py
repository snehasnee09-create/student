def student_details(name, city, usn, college):
    return {
        "name": name,
        "city": city,
        "usn": usn,
        "college": college
    }

name = input("Enter name: ")
city = input("Enter city: ")
usn = input("Enter USN: ")
college = input("Enter college: ")

print(student_details(name, city, usn, college))