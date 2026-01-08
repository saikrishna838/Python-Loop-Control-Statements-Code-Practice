m = int(input())
n = int(input())

larger = max(m, n)

for i in range(larger, (m * n) + 1):
    if i % m == 0 and i % n == 0:
        LCM = i
        break
    
print(LCM)
        