#!/usr/bin/env python3
"""
PassNote - Local Password Notebook
Main entry point
"""

import sys
import tkinter as tk
from tkinter import messagebox
from .auth import AuthenticationManager
from .ui import PasswordNotebookUI


def main():
    """Main application entry point"""
    try:
        print("Starting PassNote application...")
        
        # Create root window (hidden initially)
        root = tk.Tk()
        print("Root window created")
        root.withdraw()  # Hide the root window
        
        # Setup authentication
        print("Setting up authentication...")
        auth_manager = AuthenticationManager(root)
        
        # Perform authentication
        print("Starting authentication...")
        if not auth_manager.authenticate():
            # Authentication failed or cancelled
            print("Authentication failed or cancelled")
            root.destroy()
            sys.exit(1)
        
        print("Authentication successful!")
        
        # Authentication successful, show main UI
        root.deiconify()  # Show the root window
        root.lift()  # Bring to front
        root.focus_force()  # Force focus
        
        print("Creating main UI...")
        # Create and run main UI
        app = PasswordNotebookUI(auth_manager.get_database())
        print("Starting main UI...")
        app.run()
        
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        # Show error dialog
        try:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Fatal Error", f"Application failed to start:\n\n{str(e)}")
            root.destroy()
        except:
            print(f"Fatal error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
