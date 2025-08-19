#!/usr/bin/env python3
"""
PassNote - Multi-page Password Notebook App
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

class PassNoteApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🔐 PassNote - Password Notebook")
        self.root.geometry("800x700")
        
        # Make window impossible to miss
        self.root.configure(bg='#FF4444')  # Bright red background
        self.root.attributes('-topmost', True)  # Always on top
        
        # Force position - put it in the center of the screen
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (800 // 2)
        y = (screen_height // 2) - (700 // 2)
        self.root.geometry(f"800x700+{x}+{y}")
        
        # Ensure visibility with multiple methods
        self.root.lift()
        self.root.focus_force()
        self.root.attributes('-topmost', True)
        
        # Force window to front every 500ms
        def force_front():
            self.root.lift()
            self.root.focus_force()
            self.root.attributes('-topmost', True)
            self.root.after(500, force_front)
        
        force_front()
        
        # Store passwords (in a real app, this would be encrypted)
        self.passwords = [
            ("Gmail", "mysecretpassword123"),
            ("GitHub", "githubpass456"),
            ("Bank", "bankpassword789"),
            ("Work Email", "workemailpass"),
            ("Netflix", "netflixpass2024")
        ]
        
        # Current page
        self.current_page = "view"
        
        self.setup_ui()
        self.show_view_page()
        
    def setup_ui(self):
        """Setup the main UI with navigation"""
        # Main container
        self.main_container = ttk.Frame(self.root, padding="20")
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = ttk.Frame(self.main_container)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = ttk.Label(header_frame, text="🔐 PassNote", 
                               font=("Arial", 24, "bold"))
        title_label.pack(side=tk.LEFT)
        
        # Navigation buttons
        nav_frame = ttk.Frame(header_frame)
        nav_frame.pack(side=tk.RIGHT)
        
        self.view_btn = ttk.Button(nav_frame, text="👁️ View Passwords", 
                                  command=self.show_view_page)
        self.view_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.add_btn = ttk.Button(nav_frame, text="➕ Add Password", 
                                 command=self.show_add_page)
        self.add_btn.pack(side=tk.LEFT)
        
        # Content area
        self.content_frame = ttk.Frame(self.main_container)
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = ttk.Label(self.main_container, textvariable=self.status_var, 
                                   relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(fill=tk.X, pady=(20, 0))
        
    def show_view_page(self):
        """Show the view passwords page"""
        self.current_page = "view"
        self.update_nav_buttons()
        self.clear_content()
        
        # Page title
        page_title = ttk.Label(self.content_frame, text="👁️ View All Passwords", 
                              font=("Arial", 18, "bold"))
        page_title.pack(pady=(0, 20))
        
        # Search frame
        search_frame = ttk.Frame(self.content_frame)
        search_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Search entry
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_passwords)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=50)
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Search label
        search_label = ttk.Label(search_frame, text="Search passwords...", foreground="gray")
        search_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # Password list frame
        list_frame = ttk.Frame(self.content_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Treeview for passwords
        columns = ('Name', 'Password')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=20)
        
        # Configure columns
        self.tree.heading('Name', text='Name')
        self.tree.heading('Password', text='Password')
        self.tree.column('Name', width=300, minwidth=250)
        self.tree.column('Password', width=400, minwidth=350)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid treeview and scrollbar
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure grid weights
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_password_select)
        
        # Action buttons frame
        action_frame = ttk.Frame(self.content_frame)
        action_frame.pack(pady=(20, 0))
        
        # Copy button
        self.copy_button = ttk.Button(action_frame, text="📋 Copy Password", 
                                     command=self.copy_password, state='disabled')
        self.copy_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Edit button
        self.edit_button = ttk.Button(action_frame, text="✏️ Edit", 
                                     command=self.edit_password, state='disabled')
        self.edit_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Delete button
        self.delete_button = ttk.Button(action_frame, text="🗑️ Delete", 
                                       command=self.delete_password, state='disabled')
        self.delete_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Load passwords
        self.load_passwords()
        self.status_var.set(f"Viewing {len(self.passwords)} passwords")
        
    def show_add_page(self):
        """Show the add password page"""
        self.current_page = "add"
        self.update_nav_buttons()
        self.clear_content()
        
        # Page title
        page_title = ttk.Label(self.content_frame, text="➕ Add New Password", 
                              font=("Arial", 18, "bold"))
        page_title.pack(pady=(0, 30))
        
        # Form frame
        form_frame = ttk.LabelFrame(self.content_frame, text="Password Details", padding="20")
        form_frame.pack(fill=tk.X, padx=50)
        
        # Name field
        name_frame = ttk.Frame(form_frame)
        name_frame.pack(fill=tk.X, pady=(0, 20))
        
        name_label = ttk.Label(name_frame, text="Name:", font=("Arial", 12, "bold"))
        name_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(name_frame, textvariable=self.name_var, width=50, font=("Arial", 12))
        name_entry.pack(fill=tk.X)
        
        # Password field
        password_frame = ttk.Frame(form_frame)
        password_frame.pack(fill=tk.X, pady=(0, 20))
        
        password_label = ttk.Label(password_frame, text="Password:", font=("Arial", 12, "bold"))
        password_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                  width=50, font=("Arial", 12), show="*")
        password_entry.pack(fill=tk.X)
        
        # Show/hide password checkbox
        self.show_password_var = tk.BooleanVar()
        show_check = ttk.Checkbutton(password_frame, text="Show password", 
                                    variable=self.show_password_var, 
                                    command=lambda: self.toggle_password_visibility(password_entry))
        show_check.pack(anchor=tk.W, pady=(10, 0))
        
        # Buttons frame
        button_frame = ttk.Frame(form_frame)
        button_frame.pack(pady=(30, 0))
        
        # Save button
        save_button = ttk.Button(button_frame, text="💾 Save Password", 
                                command=self.save_password, style='Accent.TButton')
        save_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear button
        clear_button = ttk.Button(button_frame, text="🗑️ Clear Form", 
                                 command=self.clear_form)
        clear_button.pack(side=tk.LEFT)
        
        # Focus on name entry
        name_entry.focus_set()
        
        self.status_var.set("Ready to add new password")
        
    def clear_content(self):
        """Clear the content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def update_nav_buttons(self):
        """Update navigation button states"""
        if self.current_page == "view":
            self.view_btn.state(['disabled'])
            self.add_btn.state(['!disabled'])
        else:
            self.view_btn.state(['!disabled'])
            self.add_btn.state(['disabled'])
            
    def load_passwords(self):
        """Load passwords into the treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add passwords
        for name, password in self.passwords:
            # Mask password for display
            masked_password = "*" * min(len(password), 20)
            if len(password) > 20:
                masked_password += "..."
            self.tree.insert('', 'end', values=(name, masked_password))
            
    def filter_passwords(self, *args):
        """Filter passwords based on search term"""
        search_term = self.search_var.get().strip().lower()
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter and add passwords
        filtered_count = 0
        for name, password in self.passwords:
            if search_term in name.lower():
                masked_password = "*" * min(len(password), 20)
                if len(password) > 20:
                    masked_password += "..."
                self.tree.insert('', 'end', values=(name, masked_password))
                filtered_count += 1
        
        if search_term:
            self.status_var.set(f"Found {filtered_count} password(s) matching '{search_term}'")
        else:
            self.status_var.set(f"Viewing {len(self.passwords)} passwords")
            
    def on_password_select(self, event):
        """Handle password selection"""
        selection = self.tree.selection()
        if selection:
            self.copy_button.config(state='normal')
            self.edit_button.config(state='normal')
            self.delete_button.config(state='normal')
        else:
            self.copy_button.config(state='disabled')
            self.edit_button.config(state='disabled')
            self.delete_button.config(state='disabled')
            
    def copy_password(self):
        """Copy selected password to clipboard"""
        selection = self.tree.selection()
        if not selection:
            return
            
        # Get the selected item
        item = selection[0]
        name = self.tree.item(item, 'values')[0]
        
        # Find the actual password
        for stored_name, password in self.passwords:
            if stored_name == name:
                # Copy to clipboard (simplified for demo)
                self.root.clipboard_clear()
                self.root.clipboard_append(password)
                self.status_var.set(f"Copied password for '{name}' to clipboard")
                messagebox.showinfo("Copied", f"Password for '{name}' copied to clipboard!")
                break
                
    def edit_password(self):
        """Edit selected password"""
        messagebox.showinfo("Edit", "Edit functionality would go here")
        
    def delete_password(self):
        """Delete selected password"""
        selection = self.tree.selection()
        if not selection:
            return
            
        item = selection[0]
        name = self.tree.item(item, 'values')[0]
        
        result = messagebox.askyesno("Confirm Delete", 
                                   f"Are you sure you want to delete the password for '{name}'?")
        if result:
            # Remove from list
            self.passwords = [(n, p) for n, p in self.passwords if n != name]
            self.load_passwords()
            self.status_var.set(f"Deleted password for '{name}'")
            
    def toggle_password_visibility(self, entry):
        """Toggle password visibility"""
        if self.show_password_var.get():
            entry.config(show="")
        else:
            entry.config(show="*")
            
    def save_password(self):
        """Save new password"""
        name = self.name_var.get().strip()
        password = self.password_var.get()
        
        if not name:
            messagebox.showerror("Error", "Name cannot be empty")
            return
            
        if not password:
            messagebox.showerror("Error", "Password cannot be empty")
            return
            
        # Check if name already exists
        for existing_name, _ in self.passwords:
            if existing_name.lower() == name.lower():
                result = messagebox.askyesno("Duplicate Name", 
                                           f"A password with name '{name}' already exists.\n\nUpdate it?")
                if result:
                    # Update existing password
                    self.passwords = [(n, p) if n.lower() == name.lower() else (n, p) 
                                    for n, p in self.passwords]
                    self.passwords = [(n, p) if n.lower() == name.lower() else (n, p) 
                                    for n, p in self.passwords]
                    # Replace the password
                    for i, (n, p) in enumerate(self.passwords):
                        if n.lower() == name.lower():
                            self.passwords[i] = (name, password)
                            break
                    self.status_var.set(f"Updated password for '{name}'")
                    messagebox.showinfo("Success", f"Updated password for '{name}'")
                    self.clear_form()
                    return
                else:
                    return
        
        # Add new password
        self.passwords.append((name, password))
        self.status_var.set(f"Added password for '{name}'")
        messagebox.showinfo("Success", f"Added password for '{name}'")
        self.clear_form()
        
    def clear_form(self):
        """Clear the add password form"""
        self.name_var.set("")
        self.password_var.set("")
        self.show_password_var.set(False)
        
    def run(self):
        """Start the application"""
        print("🎉 PassNote app is now running!")
        print("🚨 BRIGHT RED WINDOW SHOULD BE VISIBLE NOW! 🚨")
        print("Look for a red window with 'PassNote - Password Notebook' in the title")
        print("If you don't see it, check:")
        print("  - Behind other windows")
        print("  - In the dock (look for Python icon)")
        print("  - Try Cmd+Tab to cycle through apps")
        print("  - Check Mission Control")
        
        # Force window to be visible
        self.root.after(1000, lambda: self.root.lift())
        self.root.after(2000, lambda: self.root.focus_force())
        
        self.root.mainloop()
        print("PassNote app completed")

def main():
    """Main entry point"""
    app = PassNoteApp()
    app.run()

if __name__ == "__main__":
    main()
