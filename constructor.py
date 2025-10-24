class Student:
    def __init__(self, x, y, z):  # Corrected constructor name
        self.name = x
        self.rollno = y
        self.marks = z

    def display(self):
        print("Student name: {}\nRollno: {}\nMarks: {}".format(self.name, self.rollno, self.marks))

s1 = Student("Jaheer", 101, 50)
s1.display()

s2 = Student("kalyan", 102, 100)
s2.display()

s3 = Student("Krishna",103,35)
s3.display()

s4 = Student("KOushik",104,00   )
s4.display()