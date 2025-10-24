class student:
    def __init__(self, name, roll_no):  # Corrected constructor name
        self.name = name
        self.roll_no = roll_no
        print("Inside constructor:")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)

    def update_marks(self, marks):
        self.marks = marks
        print("\nInside instance method:")
        print(f"{self.name}'s marks updated to:", self.marks)

s1 = student("Anil", 101)
s1.update_marks(85)
