def gran(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num3:
        return num2
    else:
        return num3
print(gran(10, 20, 30))
print(gran(30, 15, 25))
print(gran(10, 30, 25))
print(gran(5, 5, 5))
