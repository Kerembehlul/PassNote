import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from typing import List, Tuple, Optional
from .db import PasswordDatabase
from .clipboard import ClipboardManager


class PasswordNotebookUI:
    def __init__(self, database: PasswordDatabase):
        self.database = database
        self.clipboard = ClipboardManager()
        self.current_selection: Optional[int] = None
        
        self.root = tk.Tk()
        self.root.title("PassNote - Password Notebook")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Ensure window is visible and on top
        self.root.lift()
        self.root.focus_force()
        
        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.root.winfo_screenheight() // 2) - (500 // 2)
        self.root.geometry(f"600x500+{x}+{y}")
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        self.refresh_password_list()
    
    def setup_ui(self):
        """Setup the main UI components"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="PassNote", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Search frame
        search_frame = ttk.Frame(main_frame)
        search_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        search_frame.columnconfigure(0, weight=1)
        
        # Search entry
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search_change)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, placeholder="Search passwords...")
        search_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Add button
        add_button = ttk.Button(search_frame, text="Add New", command=self.add_password)
        add_button.grid(row=0, column=1)
        
        # Password list frame
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview for passwords
        columns = ('Name', 'Password')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Configure columns
        self.tree.heading('Name', text='Name')
        self.tree.heading('Password', text='Password')
        self.tree.column('Name', width=200, minwidth=150)
        self.tree.column('Password', width=300, minwidth=200)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid treeview and scrollbar
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_selection_change)
        
        # Action buttons frame
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=3, column=0, columnspan=3, pady=(10, 0))
        
        # Copy button
        self.copy_button = ttk.Button(action_frame, text="Copy Password", command=self.copy_password, state='disabled')
        self.copy_button.grid(row=0, column=0, padx=(0, 10))
        
        # Edit button
        self.edit_button = ttk.Button(action_frame, text="Edit", command=self.edit_password, state='disabled')
        self.edit_button.grid(row=0, column=1, padx=(0, 10))
        
        # Delete button
        self.delete_button = ttk.Button(action_frame, text="Delete", command=self.delete_password, state='disabled')
        self.delete_button.grid(row=0, column=2, padx=(0, 10))
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def refresh_password_list(self, search_term: str = ""):
        """Refresh the password list"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get passwords from database
        if search_term:
            passwords = self.database.search_passwords(search_term)
        else:
            passwords = self.database.get_passwords()
        
        # Add passwords to treeview
        for row_id, name, password in passwords:
            # Mask password for display
            masked_password = "*" * min(len(password), 20)
            if len(password) > 20:
                masked_password += "..."
            
            item = self.tree.insert('', 'end', values=(name, masked_password), tags=(row_id,))
            # Store the actual password data in tags
            self.tree.set(item, 'Password', masked_password)
        
        # Update status
        count = len(passwords)
        if search_term:
            self.status_var.set(f"Found {count} password(s) matching '{search_term}'")
        else:
            self.status_var.set(f"Total: {count} password(s)")
    
    def on_search_change(self, *args):
        """Handle search input changes"""
        search_term = self.search_var.get().strip()
        self.refresh_password_list(search_term)
    
    def on_selection_change(self, event):
        """Handle password selection change"""
        selection = self.tree.selection()
        if selection:
            self.current_selection = int(self.tree.item(selection[0], 'tags')[0])
            self.copy_button.config(state='normal')
            self.edit_button.config(state='normal')
            self.delete_button.config(state='normal')
        else:
            self.current_selection = None
            self.copy_button.config(state='disabled')
            self.edit_button.config(state='disabled')
            self.delete_button.config(state='disabled')
    
    def add_password(self):
        """Add a new password entry"""
        dialog = PasswordDialog(self.root, "Add New Password")
        if dialog.result:
            name, password = dialog.result
            try:
                self.database.add_password(name, password)
                self.refresh_password_list()
                self.status_var.set(f"Added password for '{name}'")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add password: {str(e)}")
    
    def edit_password(self):
        """Edit the selected password entry"""
        if not self.current_selection:
            return
        
        # Get current values
        passwords = self.database.get_passwords()
        current_password = None
        for row_id, name, password in passwords:
            if row_id == self.current_selection:
                current_password = (name, password)
                break
        
        if current_password:
            name, password = current_password
            dialog = PasswordDialog(self.root, "Edit Password", name, password)
            if dialog.result:
                new_name, new_password = dialog.result
                try:
                    self.database.update_password(self.current_selection, new_name, new_password)
                    self.refresh_password_list()
                    self.status_var.set(f"Updated password for '{new_name}'")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to update password: {str(e)}")
    
    def copy_password(self):
        """Copy the selected password to clipboard"""
        if not self.current_selection:
            return
        
        # Get the actual password
        passwords = self.database.get_passwords()
        for row_id, name, password in passwords:
            if row_id == self.current_selection:
                self.clipboard.copy_to_clipboard(password)
                self.status_var.set(f"Copied password for '{name}' to clipboard (will clear in 15s)")
                break
    
    def delete_password(self):
        """Delete the selected password entry"""
        if not self.current_selection:
            return
        
        # Get the name for confirmation
        passwords = self.database.get_passwords()
        name = None
        for row_id, password_name, password in passwords:
            if row_id == self.current_selection:
                name = password_name
                break
        
        if name:
            result = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete the password for '{name}'?")
            if result:
                try:
                    self.database.delete_password(self.current_selection)
                    self.refresh_password_list()
                    self.status_var.set(f"Deleted password for '{name}'")
                    self.current_selection = None
                    self.copy_button.config(state='disabled')
                    self.edit_button.config(state='disabled')
                    self.delete_button.config(state='disabled')
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to delete password: {str(e)}")
    
    def run(self):
        """Start the UI main loop"""
        self.root.mainloop()


class PasswordDialog:
    def __init__(self, parent, title, name="", password=""):
        self.result = None
        
        # Create dialog
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x200")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Setup UI
        self.setup_ui(name, password)
        
        # Wait for dialog to close
        parent.wait_window(self.dialog)
    
    def setup_ui(self, name, password):
        """Setup the dialog UI"""
        # Main frame
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Name label and entry
        ttk.Label(main_frame, text="Name:").grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        self.name_var = tk.StringVar(value=name)
        name_entry = ttk.Entry(main_frame, textvariable=self.name_var, width=40)
        name_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 10))
        
        # Password label and entry
        ttk.Label(main_frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=(0, 10))
        self.password_var = tk.StringVar(value=password)
        password_entry = ttk.Entry(main_frame, textvariable=self.password_var, width=40, show="*")
        password_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 10))
        
        # Show/hide password checkbox
        self.show_password_var = tk.BooleanVar()
        show_check = ttk.Checkbutton(main_frame, text="Show password", variable=self.show_password_var, 
                                    command=lambda: self.toggle_password_visibility(password_entry))
        show_check.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(0, 10))
        
        # OK button
        ok_button = ttk.Button(button_frame, text="OK", command=self.on_ok)
        ok_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Cancel button
        cancel_button = ttk.Button(button_frame, text="Cancel", command=self.on_cancel)
        cancel_button.pack(side=tk.LEFT)
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        
        # Focus on name entry
        name_entry.focus_set()
        
        # Bind Enter key to OK
        self.dialog.bind('<Return>', lambda e: self.on_ok())
        self.dialog.bind('<Escape>', lambda e: self.on_cancel())
    
    def toggle_password_visibility(self, entry):
        """Toggle password visibility"""
        if self.show_password_var.get():
            entry.config(show="")
        else:
            entry.config(show="*")
    
    def on_ok(self):
        """Handle OK button click"""
        name = self.name_var.get().strip()
        password = self.password_var.get()
        
        if not name:
            messagebox.showerror("Error", "Name cannot be empty")
            return
        
        if not password:
            messagebox.showerror("Error", "Password cannot be empty")
            return
        
        self.result = (name, password)
        self.dialog.destroy()
    
    def on_cancel(self):
        """Handle Cancel button click"""
        self.dialog.destroy()
