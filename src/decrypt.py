from src.utils.crypto_utils import PrivateKey


def decrypt(
    cipher: list[int], 
    private_key: PrivateKey
) -> str:
    """
    Decrypt a list of encrypted integer values using an RSA private key.

    Args:
        cipher: List of encrypted integer values.
        private_key: RSA private key represented as (d, n).
    
    Returns:
        The decrypted plaintext message.

    Raises: 
        TypeError: 
        ValueError:
    """

    if not isinstance(cipher, list):
        raise TypeError("Cipher text must be a list of integers.")

    if not isinstance(private_key, tuple):
        raise TypeError("Private key must be a tuple.")

    if len(private_key) != 2:
        raise ValueError("Private key must contain exactly two components.")
    
    d, n = private_key

    message = ""

    for value in cipher:
        if type(value) is not int:
            raise TypeError("Ciphertext values must be integer.")

        if not 0 <= value < n:
            raise ValueError("Ciphertext values must be between 0 and n-1.")

        message += chr(pow(value, d, n))

    return message