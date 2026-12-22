
from pathlib import Path

from PIL import Image

from src.encrypt import encrypt
from src.utils.crypto_utils import PublicKey


def encode_image(
    input_image_path: str | Path,
    secret_message: str,
    public_key: PublicKey,
    output_image_path: str | Path
) -> None:
    """
    Encrypt a secret message and embed it into an image using RGB LSB
    steganography.

    Args:
        input_image_path: Path to the original image.
        secret_message: Plaintext message to encrypt.
        public_key: RSA public key represented as (e, n).
        output_image_path: Path where the encoded image will be saved.

    Raises:
        TypeError: If the secret message is not a string.
        ValueError: If the message exceeds the image capacity.
        FileNotFoundError: If the input image does not exist.
    """

    if not isinstance(secret_message, str):
        raise TypeError("Secret message must be a string.")

    encrypted_message = encrypt(secret_message, public_key)

    bit_width = public_key[1].bit_length()

    binary_message = ''.join(
        format(value, f'0{bit_width}b')
        for value in encrypted_message
    )

    if len(encrypted_message) > 65535:
        raise ValueError("Encrypted message exceeds the supported length.")

    length_header = format(len(encrypted_message), '016b')
    delimiter = '1111111111111110'

    binary_message = length_header + binary_message + delimiter

    with Image.open(input_image_path) as original_image:
        image = original_image.convert('RGB')

    width, height = image.size
    available_bits = width * height * 3

    if len(binary_message) > available_bits:
        raise ValueError("Encrypted message too large for this image.")

    pixels = list(image.getdata())
    encoded_pixels = []
    message_index = 0

    for red, green, blue in pixels:
        channels = [red, green, blue]

        for i in range(3):
            if message_index >= len(binary_message):
                break

            channels[i] = (
                channels[i] & 0xFE
            ) | int(binary_message[message_index])

            message_index += 1

        encoded_pixels.append(tuple(channels))

    encoded_image = Image.new('RGB', image.size)
    encoded_image.putdata(encoded_pixels)
    encoded_image.save(output_image_path)
    