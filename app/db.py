import sqlite3
import base64
from typing import List, Tuple, Optional
from .config import get_db_path
from .crypto import PasswordCrypto


class PasswordDatabase:
    def __init__(self, crypto: PasswordCrypto):
        self.crypto = crypto
        self.db_path = get_db_path()
        self.init_database()
    
    def init_database(self):
        """Initialize database tables"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Settings table for salt and canary
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value BLOB
                )
            ''')
            
            # Passwords table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS passwords (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    password_encrypted BLOB NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
    
    def is_first_run(self) -> bool:
        """Check if this is the first run (no salt stored)"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM settings WHERE key = ?', ('salt',))
            result = cursor.fetchone()
            return result is None
    
    def store_salt(self, salt: bytes):
        """Store the encryption salt"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)
            ''', ('salt', salt))
            conn.commit()
    
    def get_salt(self) -> Optional[bytes]:
        """Retrieve the stored salt"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM settings WHERE key = ?', ('salt',))
            result = cursor.fetchone()
            return result[0] if result else None
    
    def store_canary(self, canary: bytes):
        """Store a canary value to verify decryption"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)
            ''', ('canary', canary))
            conn.commit()
    
    def get_canary(self) -> Optional[bytes]:
        """Retrieve the stored canary"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM settings WHERE key = ?', ('canary',))
            result = cursor.fetchone()
            return result[0] if result else None
    
    def add_password(self, name: str, password: str) -> int:
        """Add a new password entry"""
        encrypted_password = self.crypto.encrypt(password)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO passwords (name, password_encrypted) VALUES (?, ?)
            ''', (name, encrypted_password))
            conn.commit()
            return cursor.lastrowid
    
    def get_passwords(self) -> List[Tuple[int, str, str]]:
        """Get all password entries"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, name, password_encrypted FROM passwords ORDER BY name')
            results = cursor.fetchall()
            
            decrypted_results = []
            for row_id, name, encrypted_password in results:
                try:
                    decrypted_password = self.crypto.decrypt(encrypted_password)
                    decrypted_results.append((row_id, name, decrypted_password))
                except Exception:
                    # Skip corrupted entries
                    continue
            
            return decrypted_results
    
    def update_password(self, row_id: int, name: str, password: str):
        """Update an existing password entry"""
        encrypted_password = self.crypto.encrypt(password)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE passwords 
                SET name = ?, password_encrypted = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (name, encrypted_password, row_id))
            conn.commit()
    
    def delete_password(self, row_id: int):
        """Delete a password entry"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM passwords WHERE id = ?', (row_id,))
            conn.commit()
    
    def search_passwords(self, search_term: str) -> List[Tuple[int, str, str]]:
        """Search passwords by name"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, name, password_encrypted 
                FROM passwords 
                WHERE name LIKE ? 
                ORDER BY name
            ''', (f'%{search_term}%',))
            results = cursor.fetchall()
            
            decrypted_results = []
            for row_id, name, encrypted_password in results:
                try:
                    decrypted_password = self.crypto.decrypt(encrypted_password)
                    decrypted_results.append((row_id, name, decrypted_password))
                except Exception:
                    continue
            
            return decrypted_results
