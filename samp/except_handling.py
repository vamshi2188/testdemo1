try:
    x = int("300")  # invalid conversion
    print(x)
except ValueError:
    print("This is not a valid number.")
##################################################
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except ValueError:
    print("Invalid value encountered.")
##################################################
try:
    data = [1, 2, 3]
    print(data[8])
except Exception as e:
    print(f"An error occurred: {e}")
##################################################
try:
    num = int("500")
except ValueError:
    print("Conversion failed.")
else:
    print("Conversion successful:", num)
##################################################
try:
    file = open("sample.txt", "w")
    file.write("Hello World!. How are you")
except IOError:
    print("File operation failed.")
finally:
    file.close()
    print("File closed safely.")
