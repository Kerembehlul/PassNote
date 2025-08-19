import base64
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


class PasswordCrypto:
    def __init__(self):
        self.fernet = None
        self.salt = None
    
    def derive_key(self, master_password: str, salt: bytes = None) -> bytes:
        """Derive encryption key from master password using scrypt"""
        if salt is None:
            salt = os.urandom(16)
        
        self.salt = salt
        
        kdf = Scrypt(
            salt=salt,
            length=32,
            n=2**14,  # CPU cost
            r=8,       # Memory cost
            p=1        # Parallelization
        )
        
        key = base64.urlsafe_b64encode(kdf.derive(master_password.encode()))
        return key
    
    def setup_encryption(self, master_password: str, salt: bytes = None):
        """Setup encryption with master password"""
        key = self.derive_key(master_password, salt)
        self.fernet = Fernet(key)
    
    def encrypt(self, data: str) -> bytes:
        """Encrypt data"""
        if not self.fernet:
            raise RuntimeError("Encryption not set up")
        return self.fernet.encrypt(data.encode())
    
    def decrypt(self, encrypted_data: bytes) -> str:
        """Decrypt data"""
        if not self.fernet:
            raise RuntimeError("Encryption not set up")
        decrypted = self.fernet.decrypt(encrypted_data)
        return decrypted.decode()
    
    def get_salt(self) -> bytes:
        """Get the salt used for key derivation"""
        return self.salt
