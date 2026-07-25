from image_encryptor import ImageEncryptor

# Create encryptor
enc = ImageEncryptor(key=123)

# Test encryption
print("Encrypting image...")
enc.encrypt_image("test_image.jpg", "encrypted_image.png")

print("Decrypting image...")
enc.decrypt_image("encrypted_image.png", "decrypted_image.jpg")

print("Done! Check the files in your folder.")