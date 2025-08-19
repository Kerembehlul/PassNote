import tkinter as tk
from tkinter import ttk, messagebox
from .crypto import PasswordCrypto
from .db import PasswordDatabase
from .biometrics import BiometricAuth


class AuthenticationDialog:
    def __init__(self, parent, is_first_run=False):
        self.result = None
        self.is_first_run = is_first_run
        self.biometric_auth = BiometricAuth()
        
        # Create dialog
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("PassNote Authentication")
        self.dialog.geometry("400x300")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Force dialog to be visible and on top
        self.dialog.lift()
        self.dialog.focus_force()
        self.dialog.attributes('-topmost', True)
        
        # Center dialog on screen
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (300 // 2)
        self.dialog.geometry(f"400x300+{x}+{y}")
        
        # Ensure dialog stays on top
        self.dialog.after(100, lambda: self.dialog.lift())
        self.dialog.after(200, lambda: self.dialog.focus_force())
        
        # Setup UI
        self.setup_ui()
        
        # Wait for dialog to close
        parent.wait_window(self.dialog)
    
    def setup_ui(self):
        """Setup the authentication UI"""
        # Main frame
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        if self.is_first_run:
            title_text = "Welcome to PassNote!\nSet Master Password"
        else:
            title_text = "Unlock PassNote"
        
        title_label = ttk.Label(main_frame, text=title_text, font=("Arial", 14, "bold"), justify=tk.CENTER)
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Master password frame
        password_frame = ttk.LabelFrame(main_frame, text="Master Password", padding="10")
        password_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        password_frame.columnconfigure(1, weight=1)
        
        # Password label and entry
        ttk.Label(password_frame, text="Password:").grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(password_frame, textvariable=self.password_var, show="*", width=30)
        self.password_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 10))
        
        # Confirm password (only for first run)
        if self.is_first_run:
            ttk.Label(password_frame, text="Confirm:").grid(row=1, column=0, sticky=tk.W, pady=(0, 10))
            self.confirm_var = tk.StringVar()
            self.confirm_entry = ttk.Entry(password_frame, textvariable=self.confirm_var, show="*", width=30)
            self.confirm_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 10))
        
        # Biometric authentication frame
        if self.biometric_auth.is_available():
            bio_frame = ttk.LabelFrame(main_frame, text=f"{self.biometric_auth.get_platform_name()}", padding="10")
            bio_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
            
            bio_info = ttk.Label(bio_frame, text=f"{self.biometric_auth.get_platform_name()} is available on this system.")
            bio_info.grid(row=0, column=0, columnspan=2, pady=(0, 10))
            
            self.use_biometric_var = tk.BooleanVar(value=True)
            bio_check = ttk.Checkbutton(bio_frame, text="Use biometric authentication", variable=self.use_biometric_var)
            bio_check.grid(row=1, column=0, columnspan=2)
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        
        # OK button
        ok_text = "Set Password" if self.is_first_run else "Unlock"
        ok_button = ttk.Button(button_frame, text=ok_text, command=self.on_ok)
        ok_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Cancel button
        cancel_button = ttk.Button(button_frame, text="Cancel", command=self.on_cancel)
        cancel_button.pack(side=tk.LEFT)
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        password_frame.columnconfigure(1, weight=1)
        
        # Focus on password entry
        self.password_entry.focus_set()
        
        # Bind Enter key to OK
        self.dialog.bind('<Return>', lambda e: self.on_ok())
        self.dialog.bind('<Escape>', lambda e: self.on_cancel())
    
    def on_ok(self):
        """Handle OK button click"""
        password = self.password_var.get()
        
        if not password:
            messagebox.showerror("Error", "Master password cannot be empty")
            return
        
        if self.is_first_run:
            confirm = self.confirm_var.get()
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match")
                return
            
            if len(password) < 8:
                result = messagebox.askyesno("Warning", 
                    "Password is less than 8 characters. This is not recommended for security.\n\nContinue anyway?")
                if not result:
                    return
        
        # Store result
        self.result = {
            'password': password,
            'use_biometric': getattr(self, 'use_biometric_var', tk.BooleanVar(value=False)).get()
        }
        
        self.dialog.destroy()
    
    def on_cancel(self):
        """Handle Cancel button click"""
        self.dialog.destroy()


class AuthenticationManager:
    def __init__(self, parent):
        self.parent = parent
        self.crypto = PasswordCrypto()
        self.database = PasswordDatabase(self.crypto)
        self.biometric_auth = BiometricAuth()
    
    def authenticate(self) -> bool:
        """Perform authentication and return True if successful"""
        # Check if this is first run
        if self.database.is_first_run():
            return self._first_time_setup()
        else:
            return self._unlock_existing()
    
    def _first_time_setup(self) -> bool:
        """Handle first-time setup"""
        dialog = AuthenticationDialog(self.parent, is_first_run=True)
        if not dialog.result:
            return False
        
        password = dialog.result['password']
        use_biometric = dialog.result['use_biometric']
        
        try:
            # Setup encryption
            self.crypto.setup_encryption(password)
            
            # Store salt and canary
            salt = self.crypto.get_salt()
            canary = self.crypto.encrypt("PASSNOTE_CANARY")
            
            self.database.store_salt(salt)
            self.database.store_canary(canary)
            
            # If biometric is available and requested, test it
            if use_biometric and self.biometric_auth.is_available():
                if not self.biometric_auth.authenticate("Verify biometric setup"):
                    messagebox.showwarning("Warning", 
                        "Biometric authentication failed. You can still use the master password.")
            
            messagebox.showinfo("Success", "Master password set successfully!")
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to setup encryption: {str(e)}")
            return False
    
    def _unlock_existing(self) -> bool:
        """Unlock existing database"""
        dialog = AuthenticationDialog(self.parent, is_first_run=False)
        if not dialog.result:
            return False
        
        password = dialog.result['password']
        use_biometric = dialog.result['use_biometric']
        
        try:
            # Get stored salt
            salt = self.database.get_salt()
            if not salt:
                messagebox.showerror("Error", "Database corrupted: salt not found")
                return False
            
            # Setup encryption with stored salt
            self.crypto.setup_encryption(password, salt)
            
            # Verify canary
            stored_canary = self.database.get_canary()
            if stored_canary:
                try:
                    decrypted_canary = self.crypto.decrypt(stored_canary)
                    if decrypted_canary != "PASSNOTE_CANARY":
                        messagebox.showerror("Error", "Invalid master password")
                        return False
                except Exception:
                    messagebox.showerror("Error", "Invalid master password")
                    return False
            
            # If biometric is available and requested, require it
            if use_biometric and self.biometric_auth.is_available():
                if not self.biometric_auth.authenticate("Biometric verification required"):
                    messagebox.showerror("Error", "Biometric authentication failed")
                    return False
            
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Authentication failed: {str(e)}")
            return False
    
    def get_crypto(self) -> PasswordCrypto:
        """Get the configured crypto instance"""
        return self.crypto
    
    def get_database(self) -> PasswordDatabase:
        """Get the configured database instance"""
        return self.database
