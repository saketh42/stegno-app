import random
from typing import TypeAlias

PublicKey: TypeAlias = tuple[int, int]
PrivateKey: TypeAlias = tuple[int, int]


def is_prime(n: int) -> bool:
    """
    Check whether an integer is prime

    Args: 
        n: integer to check
        
    Returns:
        True if n is prime, otherwise False
    """
    
    if n < 2:
        return False
    
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    
    return True


def find_primes(start: int, end: int) -> list[int]:
    """
    Find all primes between a given range

    Args:
        start: Inclusive lower bound
        end: Inclusive upper bound

    Returns:
        List of all prime numbers

    Raises:
        ValueError: When end is smaller number than start
    """

    if start >= end:
        raise ValueError("Start must be smaller than end")

    prime_list = []
    
    for i in range(start, end+1):
        if is_prime(i):
            prime_list.append(i)

    return prime_list


def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common division of two integers

    Args:
        a: First integer
        b: Second integer

    Returns:
    Greatest common divisor
    """

    while b:
        a, b = b, a % b

    return abs(a)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """
    Calculate the extended GCD for 2 numbers

    Args: 
        a: first number
        b: Second number

    Returns:
    Tuple containing:
        - Greatest common divisor
        - Bézout coefficient for a
        - Bézout coefficient for b
    """

    if a == 0:
        return b, 0, 1
    
    else:
        gcd, x, y = extended_gcd(b % a, a)

        return gcd, y - (b // a) * x, x


def mod_inverse(e: int, phi: int) -> int:
    """
    Calculate the modular multiplicative inverse of e mod phi

    Args:
        e: public exponent
        phi: Eulers's totient value

    Returns:
        modular multiplicative inverse
    
    Raises:
        ValueError: If the modular inverse does not exist
    """

    divisor, x, _ = extended_gcd(e, phi)

    if divisor != 1:
        raise ValueError('Modular inverse does not exist')
    
    return x % phi


def generate_keypair(
        p: int | None = None, 
        q: int | None = None
        ) -> tuple[tuple[int, int], tuple[int, int]]:
    """
    Generate an RSA public and private key pair.

    Args:
        p: optional first prime number
        q: optional second prime number

    Returns: 
        Tuple containing:
            - Public key (e, n)
            - Private key (d, n)

    Raises: 
        ValueError: if supplied primes are invalid.
    """
    
    if p is None or q is None :
        primes = find_primes(100, 500)

        p = random.choice(primes) if not p else p
        q = random.choice(primes) if not q else q

    if not is_prime(p) or not is_prime(q):
        raise ValueError("Both p and q shoud be prime numbers.")

    if p == q:
        raise ValueError("p and q should be different prime numbers.")
    
    n = p * q
    phi = (p - 1) * (q - 1)
    
    e = random.randrange(2, phi)

    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)
    
    d = mod_inverse(e, phi)
    
    return (e, n), (d, n)