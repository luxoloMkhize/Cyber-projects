def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    
    return result

def display_welcome():
    print("=" * 60)
    print("           CAESAR CIPHER ENCRYPTION/DECRYPTION")
    print("=" * 60)
    print("\nThe Caesar Cipher shifts each letter by a specified number")
    print("of positions in the alphabet.")
    print("\nFor example, with a shift of 3:")
    print("  A → D, B → E, ... Z → C")
    print("=" * 60)

def main():
    display_welcome()
    
    while True:
        print("\n" + "-" * 60)
        print("MAIN MENU:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        print("-" * 60)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '3':
            print("\nThank you for using the Caesar Cipher program. Goodbye!")
            break
        
        if choice not in ['1', '2']:
            print("\n Invalid choice. Please enter 1, 2, or 3.")
            continue
        
        message = input("\nEnter your message: ").strip()
        
        if not message:
            print(" Message cannot be empty.")
            continue
        
        try:
            shift = int(input("Enter shift value (1-25): "))
            if shift < 1 or shift > 25:
                print(" Shift value must be between 1 and 25.")
                continue
        except ValueError:
            print(" Please enter a valid integer.")
            continue
        
        if choice == '1':
            result = caesar_cipher(message, shift, 'encrypt')
            print(f"\n ENCRYPTED message: {result}")
            
            verify = input("\nWould you like to decrypt this to verify? (y/n): ").lower()
            if verify == 'y':
                decrypted = caesar_cipher(result, shift, 'decrypt')
                print(f"   Decrypted (verification): {decrypted}")
                
        else:
            result = caesar_cipher(message, shift, 'decrypt')
            print(f"\n DECRYPTED message: {result}")
            
            verify = input("\nWould you like to encrypt this to verify? (y/n): ").lower()
            if verify == 'y':
                encrypted = caesar_cipher(result, shift, 'encrypt')
                print(f"   Encrypted (verification): {encrypted}")
        
        print("\n" + "-" * 60)
        continue_choice = input("Do you want to perform another operation? (y/n): ").lower()
        if continue_choice != 'y':
            print("\nThank you for using the Caesar Cipher program. Goodbye!")
            break

if __name__ == "__main__":
    main()