"""
Tuple Packing and Unpacking
"""
student = "Manish", 101, 95
print("Packed Tuple:")
print(student)

print()

name, roll_no, marks = student
print("Unpacked Tuple:")
print(f"Name: {name}")
print(f"Roll No: {roll_no}")
print(f"Marks: {marks}")