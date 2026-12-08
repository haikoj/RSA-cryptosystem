import secrets

def miller_rabin(n, k=40):
    """Runs Miller-Rabin probabilistic primality test.
    Running this test 40 times reduces type I error 
    to at most 4^(-40) (extremely low)"""

    # Miller-Rabin handles small numbers, though in this
    # program they are filtered out earlier by primegen function
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # s is divided by 2 until it becomes odd
    # eventually: n-1 = 2**r * s, where s is an odd number
    r = 0
    s = n-1

    while s % 2 == 0:
        r += 1
        s //= 2

    # Primality test runs maximum of k=40 rounds
    for _ in range(k):
        # chooses a random base to test whether n behaves like a prime
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, s, n)

        # First condition
        if x in (1, n-1):
            continue

        # Second condition: tries to reach n-1 by squaring x modulo n
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break

        else:
            return False

    return True
