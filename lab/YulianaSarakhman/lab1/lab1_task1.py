leg1 = float(input("Enter the first leg: "))
leg2 = float(input("Enter the second leg: "))
hypotenuse = (leg1**2 + leg2**2) ** 0.5
perimeter = leg1 + leg2 + hypotenuse
print(f"The hypotenuse of this triangle is {hypotenuse:.2f} cm")
print(f"The perimeter of this triangle is {perimeter:.2f} cm")


