
def are_coprime(e, phi):
    """This function uses the Euclidean algorithm to find
    the greatest common diviser between two numbers"""
    larger_num, smaller_num = max(e, phi), min(e, phi)

    while smaller_num != 0:
        x = larger_num - larger_num // smaller_num * smaller_num
        larger_num = smaller_num
        smaller_num = x

    return larger_num == 1

def extended_euclidean(e, phi):
    """Uses the extended Euclidean algorithm to
    calculate the modular inverse"""
    r0, r1 = phi, e
    t0, t1 = 0, 1

    while r1 != 0:
        quotient = r0 // r1

        r0, r1 = r1, r0 - quotient * r1
        t0, t1 = t1, t0 - quotient * t1

    return t0 % phi
