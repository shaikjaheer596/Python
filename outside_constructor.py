class Student:
    def __init__(self, name, roll_no):  # Use double underscores
        self.name = name
        self.roll_no = roll_no

s1 = Student("Anil", 101)
print("Before modification:")
print("Name:", s1.name)
print("Roll No:", s1.roll_no)

s1.name = "Sunil"
s1.roll_no = 202
print("\nAfter modification:")
print("Name:", s1.name)
print("Roll No:", s1.roll_no)
