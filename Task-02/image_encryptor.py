from PIL import Image
import numpy as np
import os

class ImageEncryptor:
    def __init__(self, key=42):
        self.key = key
    
    def encrypt_image(self, input_path, output_path):
        try:
            img = Image.open(input_path)
            img_array = np.array(img)
            encrypted_array = img_array ^ self.key
            encrypted_img = Image.fromarray(encrypted_array)
            encrypted_img.save(output_path)
            print(f"Image encrypted successfully: {output_path}")
        except Exception as e:
            print(f"Error during encryption: {e}")
    
    def decrypt_image(self, input_path, output_path):
        try:
            img = Image.open(input_path)
            img_array = np.array(img)
            decrypted_array = img_array ^ self.key
            decrypted_img = Image.fromarray(decrypted_array)
            decrypted_img.save(output_path)
            print(f"Image decrypted successfully: {output_path}")
        except Exception as e:
            print(f"Error during decryption: {e}")
    
    def encrypt_image_with_swap(self, input_path, output_path):
        try:
            img = Image.open(input_path)
            pixels = img.load()
            width, height = img.size
            
            encrypted_img = Image.new(img.mode, (width, height))
            encrypted_pixels = encrypted_img.load()
            
            for i in range(width):
                for j in range(height):
                    encrypted_pixels[i, j] = pixels[width-1-i, height-1-j]
            
            encrypted_img.save(output_path)
            print(f"Image encrypted with swap method: {output_path}")
        except Exception as e:
            print(f"Error during swap encryption: {e}")
    
    def decrypt_image_with_swap(self, input_path, output_path):
        self.encrypt_image_with_swap(input_path, output_path)

def main():
    print("=" * 50)
    print("IMAGE ENCRYPTION TOOL")
    print("=" * 50)
    
    encryptor = ImageEncryptor(key=123)
    
    while True:
        print("\nOptions:")
        print("1. Encrypt image (XOR method)")
        print("2. Decrypt image (XOR method)")
        print("3. Encrypt image (Pixel swap method)")
        print("4. Decrypt image (Pixel swap method)")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '5':
            print("Goodbye!")
            break
        
        if choice in ['1', '2', '3', '4']:
            input_path = input("Enter input image path: ").strip()
            
            if not os.path.exists(input_path):
                print("Input file not found!")
                continue
            
            if choice == '1':
                output_path = input("Enter output encrypted image path: ").strip()
                encryptor.encrypt_image(input_path, output_path)
            elif choice == '2':
                output_path = input("Enter output decrypted image path: ").strip()
                encryptor.decrypt_image(input_path, output_path)
            elif choice == '3':
                output_path = input("Enter output encrypted image path: ").strip()
                encryptor.encrypt_image_with_swap(input_path, output_path)
            elif choice == '4':
                output_path = input("Enter output decrypted image path: ").strip()
                encryptor.decrypt_image_with_swap(input_path, output_path)
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    try:
        from tkinter import filedialog
        from tkinter import Tk
        
        print("Tip: You can also run in command-line mode by entering file paths manually.")
        
        use_gui = input("\nUse file browser? (y/n): ").strip().lower()
        
        if use_gui == 'y':
            root = Tk()
            root.withdraw()
            
            encryptor = ImageEncryptor(key=123)
            
            input_file = filedialog.askopenfilename(
                title="Select an image to encrypt/decrypt",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
            )
            
            if input_file:
                print(f"Selected: {input_file}")
                
                output_file = filedialog.asksaveasfilename(
                    title="Save as",
                    defaultextension=".png",
                    filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
                )
                
                if output_file:
                    operation = input("\nEncrypt or Decrypt? (e/d): ").strip().lower()
                    
                    if operation == 'e':
                        encryptor.encrypt_image(input_file, output_file)
                    elif operation == 'd':
                        encryptor.decrypt_image(input_file, output_file)
                    else:
                        print("Invalid operation")
            
            root.destroy()
        else:
            main()
    except ImportError:
        print("Tkinter not available. Running command-line version...")
        main()