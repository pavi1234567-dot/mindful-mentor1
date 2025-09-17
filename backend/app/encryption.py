from cryptography.fernet import Fernet
import base64
import os

# Generate a key for encryption (in production, this should be securely stored)
KEY = Fernet.generate_key()
cipher_suite = Fernet(KEY)

def encrypt_data(data):
    """Encrypt data using Fernet symmetric encryption"""
    if isinstance(data, str):
        data = data.encode()
    encrypted_data = cipher_suite.encrypt(data)
    return base64.urlsafe_b64encode(encrypted_data).decode()

def decrypt_data(encrypted_data):
    """Decrypt data using Fernet symmetric encryption"""
    encrypted_data = base64.urlsafe_b64decode(encrypted_data.encode())
    decrypted_data = cipher_suite.decrypt(encrypted_data)
    return decrypted_data.decode()

def generate_key():
    """Generate a new encryption key"""
    return Fernet.generate_key()