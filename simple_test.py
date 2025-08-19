#!/usr/bin/env python3
"""
Minimal PassNote test - bypasses authentication for debugging
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

def simple_test():
    """Simple test without authentication"""
    print("Starting simple PassNote test...")
    
    # Create root window
    root = tk.Tk()
    root.title("🚨 PASSNOTE TEST - LOOK FOR THIS WINDOW! 🚨")
    root.geometry("800x600")
    
    # Make window impossible to miss
    root.configure(bg='red')
    root.attributes('-topmost', True)  # Always on top
    
    # Force position - put it in the center of the screen
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (800 // 2)
    y = (screen_height // 2) - (600 // 2)
    root.geometry(f"800x600+{x}+{y}")
    
    # Ensure visibility with multiple methods
    root.lift()
    root.focus_force()
    root.attributes('-topmost', True)
    
    # Add a bright background
    root.configure(bg='#FF4444')
    
    # Main frame with bright colors
    main_frame = tk.Frame(root, bg='#FF6666', relief='raised', bd=5)
    main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
    
    # Title with bright colors
    title_label = tk.Label(main_frame, 
                          text="🚨 PASSNOTE TEST WINDOW 🚨", 
                          font=("Arial", 24, "bold"),
                          bg='#FF6666',
                          fg='white')
    title_label.pack(pady=(30, 20))
    
    # Subtitle
    subtitle = tk.Label(main_frame, 
                       text="If you can see this, Tkinter is working!", 
                       font=("Arial", 16),
                       bg='#FF6666',
                       fg='white')
    subtitle.pack(pady=(0, 30))
    
    # Info box
    info_frame = tk.Frame(main_frame, bg='white', relief='sunken', bd=3)
    info_frame.pack(fill=tk.X, padx=20, pady=20)
    
    info_text = """This is a test to verify that Tkinter windows are visible.

If you can see this red window with white text, then:
✅ Tkinter is working
✅ Windows are visible
✅ We can fix the main app

If you can't see this window, there's a deeper issue."""
    
    info_label = tk.Label(info_frame, text=info_text, 
                         font=("Arial", 12),
                         bg='white',
                         fg='black',
                         justify=tk.LEFT,
                         wraplength=600)
    info_label.pack(padx=20, pady=20)
    
    # Button frame
    button_frame = tk.Frame(main_frame, bg='#FF6666')
    button_frame.pack(pady=30)
    
    # Test button
    test_button = tk.Button(button_frame, 
                           text="🎯 TEST BUTTON - CLICK ME!", 
                           font=("Arial", 14, "bold"),
                           bg='#44FF44',
                           fg='black',
                           relief='raised',
                           bd=5,
                           command=lambda: messagebox.showinfo("SUCCESS!", "🎉 UI is working! 🎉"))
    test_button.pack(side=tk.LEFT, padx=10)
    
    # Exit button
    exit_button = tk.Button(button_frame, 
                           text="❌ EXIT", 
                           font=("Arial", 14, "bold"),
                           bg='#FF4444',
                           fg='white',
                           relief='raised',
                           bd=5,
                           command=root.quit)
    exit_button.pack(side=tk.LEFT, padx=10)
    
    # Force window to front every 500ms
    def force_front():
        root.lift()
        root.focus_force()
        root.attributes('-topmost', True)
        root.after(500, force_front)
    
    force_front()
    
    print("🚨 BRIGHT RED TEST WINDOW SHOULD BE VISIBLE NOW! 🚨")
    print("Look for a red window with 'PASSNOTE TEST' in the title")
    print("If you don't see it, check:")
    print("  - Behind other windows")
    print("  - In the dock (look for Python icon)")
    print("  - Try Cmd+Tab to cycle through apps")
    
    # Start main loop
    root.mainloop()
    print("Simple test completed")

if __name__ == "__main__":
    simple_test()
