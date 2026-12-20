from src.utils.crypto_utils import PublicKey


def encrypt(message: str, 
            public_key: PublicKey
) -> list[int]:
    """
    Encrypt a plaintext message using an RSA public key.
 
    Args:
        message: Plaintext message to encrypt.
        public_key: RSA public key represented as (e, n).

    Returns:
        List of encrypted integer values.

    Raises:
        TypeError: If message is not a string.
        TypeError: If the public key is invalid.
    """
    if not isinstance(message, str):
        raise TypeError("Message must be a string")

    e, n = public_key

    if not isinstance(e, int) or not isinstance(n, int):
        raise TypeError("Public key componenets must be integers.")

    if e <= 0 or n <= 0:
        raise ValueError("Public key components must be positive.")

    cipher: list[int] = []

    for char in message:
        cipher.append(pow(ord(char), e, n))
    
    return cipher
