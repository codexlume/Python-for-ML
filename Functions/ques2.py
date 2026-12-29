def convert_temp(c):
    return c * 9/5 + 32
temp = int(input("Enter Temperature: "))

result = convert_temp(temp)

print("Temp in f : " , result)
