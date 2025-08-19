#!/usr/bin/env python3
"""
Simple Working PassNote - Guaranteed to show content
"""

import tkinter as tk
from tkinter import ttk, messagebox

class SimplePassNote:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🔐 PassNote - Working Version")
        self.root.geometry("600x500")
        
        # Make window visible and work with dark mode
        self.root.configure(bg='#2d2d2d')  # Dark gray background
        self.root.attributes('-topmost', True)
        
        # Center window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (600 // 2)
        y = (self.root.winfo_screenheight() // 2) - (500 // 2)
        self.root.geometry(f"600x500+{x}+{y}")
        
        # Force visibility
        self.root.lift()
        self.root.focus_force()
        
        # Sample passwords
        self.passwords = [
            ("Gmail", "gmailpass123"),
            ("GitHub", "githubpass456"),
            ("Bank", "bankpass789")
        ]
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup a very simple UI that works with dark mode"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#3c3c3c', relief='raised', bd=3)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = tk.Label(main_frame, text="🔐 PassNote", 
                        font=("Arial", 20, "bold"), 
                        bg='#3c3c3c', fg='#00ff00')  # Green text on dark background
        title.pack(pady=20)
        
        # Navigation buttons
        nav_frame = tk.Frame(main_frame, bg='#3c3c3c')
        nav_frame.pack(pady=10)
        
        view_btn = tk.Button(nav_frame, text="👁️ View Passwords", 
                            command=self.show_view_page,
                            bg='#4a90e2', fg='white', font=("Arial", 12))  # Blue button
        view_btn.pack(side=tk.LEFT, padx=5)
        
        add_btn = tk.Button(nav_frame, text="➕ Add Password", 
                           command=self.show_add_page,
                           bg='#50c878', fg='white', font=("Arial", 12))  # Green button
        add_btn.pack(side=tk.LEFT, padx=5)
        
        # Content area
        self.content_frame = tk.Frame(main_frame, bg='#3c3c3c', relief='sunken', bd=2)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Show view page by default
        self.show_view_page()
        
    def show_view_page(self):
        """Show passwords page"""
        self.current_page = "view"
        # Clear content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Page title
        title = tk.Label(self.content_frame, text="👁️ View Passwords", 
                        font=("Arial", 16, "bold"), bg='#3c3c3c', fg='#00ff00')
        title.pack(pady=10)
        
        # Search box
        search_frame = tk.Frame(self.content_frame, bg='#3c3c3c')
        search_frame.pack(pady=10)
        
        search_label = tk.Label(search_frame, text="Search:", bg='#3c3c3c', fg='#ffffff')
        search_label.pack(side=tk.LEFT)
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30, 
                               bg='#555555', fg='#ffffff', insertbackground='#ffffff')
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Password list
        list_frame = tk.Frame(self.content_frame, bg='#3c3c3c')
        list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Headers
        header_frame = tk.Frame(list_frame, bg='#555555')
        header_frame.pack(fill=tk.X)
        
        name_header = tk.Label(header_frame, text="Name", font=("Arial", 12, "bold"), 
                              bg='#555555', fg='#ffffff', width=20)
        name_header.pack(side=tk.LEFT, padx=5, pady=5)
        
        pass_header = tk.Label(header_frame, text="Password", font=("Arial", 12, "bold"), 
                              bg='#555555', fg='#ffffff', width=20)
        pass_header.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Password entries
        for i, (name, password) in enumerate(self.passwords):
            # Alternate row colors for better visibility
            row_color = '#4a4a4a' if i % 2 == 0 else '#3c3c3c'
            row_frame = tk.Frame(list_frame, bg=row_color)
            row_frame.pack(fill=tk.X, pady=1)
            
            name_label = tk.Label(row_frame, text=name, bg=row_color, fg='#ffffff', width=20)
            name_label.pack(side=tk.LEFT, padx=5)
            
            pass_label = tk.Label(row_frame, text="*" * len(password), bg=row_color, fg='#ffffff', width=20)
            pass_label.pack(side=tk.LEFT, padx=5)
            
            copy_btn = tk.Button(row_frame, text="Copy", 
                                command=lambda p=password: self.copy_password(p),
                                bg='#ffd700', fg='#000000', font=("Arial", 10))  # Gold button
            copy_btn.pack(side=tk.LEFT, padx=5)
        
        # Status
        status = tk.Label(self.content_frame, text=f"Total: {len(self.passwords)} passwords", 
                         bg='#3c3c3c', fg='#cccccc')
        status.pack(pady=10)
        
    def show_add_page(self):
        """Show add password page"""
        self.current_page = "add"
        # Clear content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Page title
        title = tk.Label(self.content_frame, text="➕ Add New Password", 
                        font=("Arial", 16, "bold"), bg='#3c3c3c', fg='#00ff00')
        title.pack(pady=10)
        
        # Form
        form_frame = tk.Frame(self.content_frame, bg='#3c3c3c')
        form_frame.pack(pady=20)
        
        # Name field
        name_frame = tk.Frame(form_frame, bg='#3c3c3c')
        name_frame.pack(pady=10)
        
        name_label = tk.Label(name_frame, text="Name:", bg='#3c3c3c', fg='#ffffff', font=("Arial", 12))
        name_label.pack(anchor=tk.W)
        
        self.name_var = tk.StringVar()
        name_entry = tk.Entry(name_frame, textvariable=self.name_var, width=40, font=("Arial", 12), 
                             bg='#555555', fg='#ffffff', insertbackground='#ffffff')
        name_entry.pack(pady=5)
        
        # Password field
        pass_frame = tk.Frame(form_frame, bg='#3c3c3c')
        pass_frame.pack(pady=10)
        
        pass_label = tk.Label(pass_frame, text="Password:", bg='#3c3c3c', fg='#ffffff', font=("Arial", 12))
        pass_label.pack(anchor=tk.W)
        
        self.pass_var = tk.StringVar()
        pass_entry = tk.Entry(pass_frame, textvariable=self.pass_var, width=40, font=("Arial", 12), 
                             show="*", bg='#555555', fg='#ffffff', insertbackground='#ffffff')
        pass_entry.pack(pady=5)
        
        # Show password checkbox
        self.show_var = tk.BooleanVar()
        show_check = tk.Checkbutton(pass_frame, text="Show password", 
                                   variable=self.show_var, bg='#3c3c3c', fg='#ffffff',
                                   command=lambda: self.toggle_show(pass_entry))
        show_check.pack(anchor=tk.W, pady=5)
        
        # Buttons
        button_frame = tk.Frame(form_frame, bg='#3c3c3c')
        button_frame.pack(pady=20)
        
        save_btn = tk.Button(button_frame, text="💾 Save", 
                            command=self.save_password,
                            bg='#50c878', fg='white', font=("Arial", 12))  # Green button
        save_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(button_frame, text="🗑️ Clear", 
                             command=self.clear_form,
                             bg='#ff6b6b', fg='white', font=("Arial", 12))  # Red button
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Focus on name entry
        name_entry.focus_set()
        
    def toggle_show(self, entry):
        """Toggle password visibility"""
        if self.show_var.get():
            entry.config(show="")
        else:
            entry.config(show="*")
            
    def save_password(self):
        """Save new password"""
        name = self.name_var.get().strip()
        password = self.pass_var.get()
        
        if not name or not password:
            messagebox.showerror("Error", "Please fill in both fields")
            return
            
        # Check if name already exists
        for i, (existing_name, _) in enumerate(self.passwords):
            if existing_name.lower() == name.lower():
                # Update existing password
                self.passwords[i] = (name, password)
                messagebox.showinfo("Updated", f"Updated password for {name}")
                self.clear_form()
                return
            
        # Add new password
        self.passwords.append((name, password))
        messagebox.showinfo("Success", f"Added password for {name}")
        self.clear_form()
        
        # Refresh the view if we're on the view page
        if self.current_page == "view":
            self.show_view_page()
        
    def clear_form(self):
        """Clear the form"""
        self.name_var.set("")
        self.pass_var.set("")
        self.show_var.set(False)
        
    def copy_password(self, password):
        """Copy password to clipboard"""
        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
        
    def run(self):
        """Start the app"""
        print("🚨 SIMPLE PASSNOTE SHOULD BE VISIBLE NOW! 🚨")
        print("Look for a white window with red border")
        print("You should see 'PassNote' title and buttons")
        
        # Force visibility
        self.root.after(1000, lambda: self.root.lift())
        self.root.after(2000, lambda: self.root.focus_force())
        
        self.root.mainloop()

def main():
    app = SimplePassNote()
    app.run()

if __name__ == "__main__":
    main()
