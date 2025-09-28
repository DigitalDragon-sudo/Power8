def is_power_of_8(n):

    if n <= 0:
        return False
  
    if n & (n - 1) != 0:
        return False
    
    count = 0
    while n > 1:
        n >>= 1 
        
        count += 1


    return count % 3 == 0

num = int(input("Enter your number: "))

if is_power_of_8(num):
    print("Yes,", num, "is the power of 8")
else:
    print("No,", num, "is not the power of 8")
