m = int(input())
n = int(input())

smaller = min(m, n)

for i in range(smaller, 0, -1):
    if (m % i) == 0 and (n % i) == 0:
        GCD = i
        break
print(GCD)

    