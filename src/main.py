from sieve_of_eratosthenes import sieve
from generator import keygen
from rsa import encrypt, decrypt

def main():
    """Runs the RSA cryptosystem"""

    while True:
        print("\n---------- RSA CRYPTOSYSTEM ----------")
        print("1: Generate RSA keys")
        print("2: Encrypt your message")
        print("3: Decrypt a message")
        print("0: Quit")
        option = input("\nChoose an option 1, 2, 3 or 0: ")

        if option == "0":
            break

        if option == "1":
            small_primes = sieve(10000)
            public_key, private_key = keygen(small_primes)

            print("\n---------- PUBLIC KEY ----------")
            print(f"\n MODULUS n:\n {public_key[0]}")
            print(f"\nPUBLIC EXPONENT e:\n {public_key[1]}")

            print("\n---------- PRIVATE KEY ----------")
            print(f"\nMODULUS n:\n {private_key[0]}")
            print(f"\nPRIVATE EXPONENT d:\n {private_key[1]}")
            print("_________________________________________" \
            "_______________________________________")


        elif option == "2":
            try:
                message = input("\nYour message to Bob, which Eve cannot read: ")
                n = int(input("\nEnter your modulus: "))
                e = int(input("\nEnter public exponent e: "))

                ciphertext = encrypt(message, (n, e))

                print("\n\n---------- CIPHERTEXT ----------")
                print(f"\n{ciphertext}")
                print("\n----------------------------------")

            except ValueError as error:
                print(f"\nError: {error}")

        elif option == "3":
            try:
                ciphertext = int(input("\nEnter ciphertext: "))
                n = int(input("\nEnter your modulus: "))
                d = int(input("\nEnter your private exponent d: "))

                decrypted_message = decrypt(ciphertext, (n, d))

                print("\n\n---------- DECRYPTED MESSAGE ----------")
                print(f"\n{decrypted_message}")
                print("\n----------------------------------")

            except (ValueError, UnicodeDecodeError) as error:
                print(f"\nError: {error}")

        else: print("\nChoose 0, 1, 2 or 3.")


if __name__ == "__main__":
    main()
