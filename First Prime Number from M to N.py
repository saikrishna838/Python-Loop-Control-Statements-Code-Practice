m = int(input())
n = int(input())

found_prime = False

for num in range(m, n + 1):
    is_prime = True
    if num < 2:
        is_prime = False
    else:
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
    
    if is_prime:
        print(num)
        found_prime = True
        break
    
if not found_prime:
    print("No prime numbers in the given range")