
# 1. Area of a Circle
import math

radius = float(input("Enter circle radius: "))
area = math.pi * radius ** 2
print("Area of circle:", area)


# 2. Swap Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a, b = b, a

print("After swapping:", a, b)


# 3. Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32

print("Fahrenheit:", fahrenheit)


# 4. Total Marks and Percentage
total = 0

for i in range(5):
    marks = float(input(f"Enter marks of subject {i + 1}: "))
    total += marks

percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage)


# 5. Integer and Float Conversion
number = int(input("Enter an integer: "))
print("Integer to Float:", float(number))

decimal = float(input("Enter a float: "))
print("Float to Integer:", int(decimal))


# 6. Daily Sales Report
sales = [12000, 8500, 15000, 9800, 11200]

print("Total Sales:", sum(sales))
print("Highest Sales:", max(sales))
print("Lowest Sales:", min(sales))


# 7. Class Attendance Register
present_students = []

for i in range(5):
    name = input(f"Enter student {i + 1} name: ")
    present_students.append(name)

print("Present Students:", present_students)


# 8. Online Shopping Cart
cart = ["Shirt", "Shoes", "Watch"]

new_item = input("Enter new shopping item: ")
cart.append(new_item)

print("Updated Cart:", cart)


# 9. Hospital Appointment Queue
queue = ["Ali", "Sara", "Usman", "Hina"]

emergency_patient = input("Enter emergency patient name: ")
queue.insert(1, emergency_patient)

print("Updated Patient Queue:", queue)


# 10. Event Guest List
guests = ["Ahmed", "Bilal", "Zara", "Noor", "Farhan"]

guests.remove("Zara")
print("After removing Zara:", guests)

guests.pop()
print("After removing last guest:", guests)
