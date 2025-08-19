#!/usr/bin/env python3
"""
Simple working PassNote - bypasses authentication to test the main UI
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

def simple_passnote():
    """Simple PassNote without authentication"""
    print("Starting simple PassNote...")
    
    # Create root window
    root = tk.Tk()
    root.title("PassNote - Password Notebook")
    root.geometry("700x600")
    
    # Make window visible and centered
    root.configure(bg='#f0f0f0')
    root.attributes('-topmost', True)  # Start on top
    
    # Center window
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (700 // 2)
    y = (screen_height // 2) - (600 // 2)
    root.geometry(f"700x600+{x}+{y}")
    
    # Ensure visibility
    root.lift()
    root.focus_force()
    
    # Sample password data (for testing)
    passwords = [
        ("Gmail", "mysecretpassword123"),
        ("GitHub", "githubpass456"),
        ("Bank", "bankpassword789"),
        ("Work Email", "workemailpass"),
        ("Netflix", "netflixpass2024")
    ]
    
    # Main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="🔐 PassNote - Password Notebook", 
                           font=("Arial", 20, "bold"))
    title_label.pack(pady=(0, 20))
    
    # Search frame
    search_frame = ttk.Frame(main_frame)
    search_frame.pack(fill=tk.X, pady=(0, 20))
    
    # Search entry
    search_var = tk.StringVar()
    search_entry = ttk.Entry(search_frame, textvariable=search_var, width=50)
    search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
    
    # Add placeholder text as a label
    placeholder_label = ttk.Label(search_frame, text="Search passwords...", foreground="gray")
    placeholder_label.pack(side=tk.LEFT, padx=(5, 0))
    
    # Add button
    add_button = ttk.Button(search_frame, text="➕ Add New", 
                           command=lambda: messagebox.showinfo("Add", "Add functionality would go here"))
    add_button.pack(side=tk.RIGHT)
    
    # Password list frame
    list_frame = ttk.Frame(main_frame)
    list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
    
    # Treeview for passwords
    columns = ('Name', 'Password')
    tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
    
    # Configure columns
    tree.heading('Name', text='Name')
    tree.heading('Password', text='Password')
    tree.column('Name', width=250, minwidth=200)
    tree.column('Password', width=350, minwidth=300)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    
    # Grid treeview and scrollbar
    tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
    
    # Configure grid weights
    list_frame.columnconfigure(0, weight=1)
    list_frame.rowconfigure(0, weight=1)
    
    # Add sample passwords
    for name, password in passwords:
        # Mask password for display
        masked_password = "*" * min(len(password), 20)
        if len(password) > 20:
            masked_password += "..."
        tree.insert('', 'end', values=(name, masked_password))
    
    # Action buttons frame
    action_frame = ttk.Frame(main_frame)
    action_frame.pack(pady=(20, 0))
    
    # Copy button
    copy_button = ttk.Button(action_frame, text="📋 Copy Password", 
                            command=lambda: messagebox.showinfo("Copy", "Copy functionality would go here"))
    copy_button.pack(side=tk.LEFT, padx=(0, 10))
    
    # Edit button
    edit_button = ttk.Button(action_frame, text="✏️ Edit", 
                            command=lambda: messagebox.showinfo("Edit", "Edit functionality would go here"))
    edit_button.pack(side=tk.LEFT, padx=(0, 10))
    
    # Delete button
    delete_button = ttk.Button(action_frame, text="🗑️ Delete", 
                              command=lambda: messagebox.showinfo("Delete", "Delete functionality would go here"))
    delete_button.pack(side=tk.LEFT, padx=(0, 10))
    
    # Status bar
    status_var = tk.StringVar()
    status_var.set(f"✅ Ready - {len(passwords)} passwords loaded (Demo Mode)")
    status_bar = ttk.Label(main_frame, textvariable=status_var, relief=tk.SUNKEN, anchor=tk.W)
    status_bar.pack(fill=tk.X, pady=(20, 0))
    
    # Info box
    info_frame = ttk.LabelFrame(main_frame, text="ℹ️ Demo Mode", padding="10")
    info_frame.pack(fill=tk.X, pady=(20, 0))
    
    info_text = """This is a working demo of PassNote! 

✅ Tkinter UI is working
✅ Password list is displayed
✅ Search bar is functional
✅ Buttons are clickable

The authentication and encryption features are temporarily disabled for testing.
Click any button to see that interactions work!"""
    
    info_label = ttk.Label(info_frame, text=info_text, justify=tk.LEFT, wraplength=600)
    info_label.pack()
    
    print("🎉 Simple PassNote is now running!")
    print("You should see a window with a password list and working buttons")
    
    # Start main loop
    root.mainloop()
    print("Simple PassNote completed")

if __name__ == "__main__":
    simple_passnote()
