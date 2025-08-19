#!/usr/bin/env python3
"""
Simple Tkinter test to debug the blank page issue
"""

import tkinter as tk
from tkinter import ttk, messagebox

def test_basic_tkinter():
    """Test basic Tkinter functionality"""
    print("Starting Tkinter test...")
    
    # Create root window
    root = tk.Tk()
    root.title("Tkinter Test")
    root.geometry("400x300")
    
    # Add some content
    label = ttk.Label(root, text="Hello! This is a Tkinter test.", font=("Arial", 16))
    label.pack(pady=50)
    
    button = ttk.Button(root, text="Click Me!", command=lambda: messagebox.showinfo("Test", "Button works!"))
    button.pack(pady=20)
    
    # Center window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (400 // 2)
    y = (root.winfo_screenheight() // 2) - (300 // 2)
    root.geometry(f"400x300+{x}+{y}")
    
    # Ensure visibility
    root.lift()
    root.focus_force()
    
    print("Tkinter test window should be visible now")
    print("If you don't see it, check behind other windows or in the dock")
    
    # Start main loop
    root.mainloop()

if __name__ == "__main__":
    test_basic_tkinter()
