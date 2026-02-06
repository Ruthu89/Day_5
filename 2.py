from task_1 import calculation

length = float(input("Enter length: "))
width = float(input("Enter width: "))

area, perimeter = calc_rectangle(length, width)

print(f"Area: {area}, Perimeter: {perimeter}")
