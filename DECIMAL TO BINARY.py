n = int(input("Enter a decimal number: "))
b = ""

while n > 0:        
    r = n % 2
    t = ""

    for i in range(1):   
        t = str(r) + b

    b = t
    n = n // 2

print("Binary number is:", b)
