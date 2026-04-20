student_name = ("John Doe", "Jane Smith", "Alice Johnson", "Bob Brown")
name = input("Enter a student name:")
if name in student_name:
    print(name, "is in the list if students.")
else:
    not_in_list = name
    print(name, "is not in the list of students.")
    