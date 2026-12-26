"""
Count number of objects
"""
class Student:
    # Class Variable
    count = 0

    # Constructor
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        Student.count += 1

    # Instance Mehtod
    def check_result(self):
        if self.marks >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")

    # Instance Mehtod
    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Marks: {self.marks}")

if __name__ == "__main__":
    s1 = Student("Manish", 101, 95)
    s1.display()
    s1.check_result()

    print()

    s2 = Student("Krishna", 102, 38)
    s2.display()
    s2.check_result()

    print(f"\nTotal objects created: {Student.count}")




