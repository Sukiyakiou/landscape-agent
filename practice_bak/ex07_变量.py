def is_prime(n):
    for x in range(2,int(n**0.5) + 1):
        if n % x == 0:
            return False
    else:
        return True
for x in range(2,51):
    if is_prime(x):
        print(x)

