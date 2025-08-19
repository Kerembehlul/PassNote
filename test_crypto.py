#!/usr/bin/env python3
"""
Test script for PassNote encryption
"""

import sys
import os

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from app.crypto import PasswordCrypto

def test_encryption():
    """Test the encryption/decryption functionality"""
    print("Testing PassNote encryption...")
    
    # Create crypto instance
    crypto = PasswordCrypto()
    
    # Test password
    master_password = "test_password_123"
    test_data = "my_secret_password_here"
    
    print(f"Master password: {master_password}")
    print(f"Test data: {test_data}")
    
    # Setup encryption
    crypto.setup_encryption(master_password)
    print(f"Salt: {crypto.get_salt().hex()}")
    
    # Encrypt
    encrypted = crypto.encrypt(test_data)
    print(f"Encrypted: {encrypted.hex()}")
    
    # Decrypt
    decrypted = crypto.decrypt(encrypted)
    print(f"Decrypted: {decrypted}")
    
    # Verify
    if decrypted == test_data:
        print("✅ Encryption test PASSED")
    else:
        print("❌ Encryption test FAILED")
    
    # Test with different salt
    print("\nTesting with different salt...")
    crypto2 = PasswordCrypto()
    crypto2.setup_encryption(master_password, crypto.get_salt())
    
    decrypted2 = crypto2.decrypt(encrypted)
    if decrypted2 == test_data:
        print("✅ Salt reuse test PASSED")
    else:
        print("❌ Salt reuse test FAILED")

if __name__ == "__main__":
    test_encryption()
