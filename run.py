#!/usr/bin/env python3
"""
Simple launcher for PassNote
"""

import sys
import os

# Suppress Tk deprecation warning
os.environ['TK_SILENCE_DEPRECATION'] = '1'

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

# Import and run main
from app.main import main

if __name__ == "__main__":
    main()
