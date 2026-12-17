def encrypt(message, public_key):
    """Encrypt a utf-8 message using the public key"""
    n, e = public_key

    # 0x01 byte is added to ensure that in case the message starts
    # with a null byte, it is not lost during the integer conversion
    msg = int.from_bytes(b"\x01" + message.encode("utf-8"), "big")

    if msg >= n:
        raise ValueError("The message was too long")

    return pow(msg, e, n)


def decrypt(ciphertext, private_key):
    """Decrypt the ciphertext using the private key."""
    n, d = private_key
    msg = pow(ciphertext, d, n)
    # Calculates the amount of bytes needed for representing this message
    msg_length = (msg.bit_length()+7) // 8

    # [1:] is used to ignore the byte added in the encrypt function
    return msg.to_bytes(msg_length, "big")[1:].decode("utf-8")
