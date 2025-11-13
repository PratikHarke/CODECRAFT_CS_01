def caesar_cipher(text, shift, mode):
    """
    Encrypts or decrypts a message using the Caesar Cipher algorithm.

    :param text: The message (string) to process.
    :param shift: The numeric shift value.
    :param mode: 'encrypt' or 'decrypt'.
    :return: The processed message (string).
    """
    result = ""

    # Adjust shift for decryption
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if 'a' <= char <= 'z':
            # Handle lowercase letters
            start = ord('a')
            # The modulo 26 ensures the shift wraps around the alphabet
            shifted_ord = (ord(char) - start + shift) % 26 + start
            result += chr(shifted_ord)
        elif 'A' <= char <= 'Z':
            # Handle uppercase letters
            start = ord('A')
            shifted_ord = (ord(char) - start + shift) % 26 + start
            result += chr(shifted_ord)
        else:
            # Keep non-alphabetic characters as they are
            result += char
    return result

def main():
    """
    Main function to handle user input and run the cipher.
    """
    print("--- Caesar Cipher Program ---")
    while True:
        try:
            # 1. Get Mode
            mode = input("Do you want to (e)ncrypt or (d)ecrypt? ").lower()
            if mode.startswith('e'):
                mode = 'encrypt'
            elif mode.startswith('d'):
                mode = 'decrypt'
            else:
                print("Invalid choice. Please enter 'e' or 'd'.")
                continue

            # 2. Get Message
            message = input("Enter your message: ")

            # 3. Get Shift Key
            shift_input = input("Enter the shift value (a number): ")
            shift = int(shift_input)
            
            # The key should be between 0 and 25 for simplicity, 
            # as any value outside will just wrap around anyway.
            shift = shift % 26

            # 4. Process and Display Result
            processed_message = caesar_cipher(message, shift, mode)
            
            action_word = "Encrypted" if mode == 'encrypt' else "Decrypted"
            
            print(f"\n--- Result ---")
            print(f"Original Message: {message}")
            print(f"Shift Value: {shift}")
            print(f"{action_word} Message: {processed_message}")
            print("--------------\n")
            
        except ValueError:
            print("\n**Error:** The shift value must be a whole number. Please try again.\n")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}\n")

        # 5. Ask to continue
        again = input("Do you want to run the program again? (y/n): ").lower()
        if not again.startswith('y'):
            print("Thank you for using the Caesar Cipher program. Goodbye!")
            break

if __name__ == "__main__":
    main()