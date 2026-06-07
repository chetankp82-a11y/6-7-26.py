base_number_text = input("Enter the  base number:")
base_number = int(base_number_text)
exponent = input("Enter the exponent:")
exponent = int(exponent)

result = 1
for i in range(exponent):
    result = result * base_number
print(f"{result}")
