def area(shape_type: str, b: float, c: float) -> float:
    if shape_type.lower() == "rectangle":
        return f"Area of rectangle is: {b*c}"
    elif shape_type.lower() == "triangle":
        return f"Area of triangle is: {b*c}"


s = input("Enter shape")
a, b = int(input("Enter length: ")), int(input("Enter length: "))
print(area(s, a, b))
