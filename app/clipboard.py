import platform
import threading
import time
from typing import Optional


class ClipboardManager:
    def __init__(self):
        self.platform = platform.system().lower()
        self._setup_platform_specific()
        self._clear_timer: Optional[threading.Timer] = None
    
    def _setup_platform_specific(self):
        """Setup platform-specific clipboard operations"""
        if self.platform == 'darwin':  # macOS
            try:
                import subprocess
                self._copy_command = ['pbcopy']
                self._clear_command = ['pbcopy']
                self._macos_clipboard = True
            except ImportError:
                self._macos_clipboard = False
        elif self.platform == 'windows':
            try:
                import pyperclip
                self._pyperclip = pyperclip
                self._windows_clipboard = True
            except ImportError:
                self._windows_clipboard = False
        else:
            # Fallback to pyperclip for other platforms
            try:
                import pyperclip
                self._pyperclip = pyperclip
                self._fallback_clipboard = True
            except ImportError:
                self._fallback_clipboard = False
    
    def copy_to_clipboard(self, text: str, auto_clear_seconds: int = 15):
        """Copy text to clipboard with optional auto-clear"""
        if not text:
            return
        
        # Cancel any existing clear timer
        if self._clear_timer:
            self._clear_timer.cancel()
        
        # Copy to clipboard
        success = self._copy_text(text)
        
        if success and auto_clear_seconds > 0:
            # Set timer to clear clipboard
            self._clear_timer = threading.Timer(auto_clear_seconds, self._clear_clipboard)
            self._clear_timer.start()
    
    def _copy_text(self, text: str) -> bool:
        """Copy text to clipboard using platform-specific method"""
        try:
            if self.platform == 'darwin' and self._macos_clipboard:
                return self._copy_macos(text)
            elif self.platform == 'windows' and self._windows_clipboard:
                return self._copy_windows(text)
            elif hasattr(self, '_fallback_clipboard') and self._fallback_clipboard:
                return self._copy_fallback(text)
            else:
                return False
        except Exception:
            return False
    
    def _copy_macos(self, text: str) -> bool:
        """Copy text using macOS pbcopy"""
        try:
            import subprocess
            process = subprocess.Popen(self._copy_command, stdin=subprocess.PIPE, text=True)
            process.communicate(input=text)
            return process.returncode == 0
        except Exception:
            return False
    
    def _copy_windows(self, text: str) -> bool:
        """Copy text using Windows pyperclip"""
        try:
            self._pyperclip.copy(text)
            return True
        except Exception:
            return False
    
    def _copy_fallback(self, text: str) -> bool:
        """Copy text using fallback pyperclip"""
        try:
            self._pyperclip.copy(text)
            return True
        except Exception:
            return False
    
    def _clear_clipboard(self):
        """Clear the clipboard"""
        try:
            if self.platform == 'darwin' and self._macos_clipboard:
                self._clear_macos()
            elif self.platform == 'windows' and self._windows_clipboard:
                self._clear_windows()
            elif hasattr(self, '_fallback_clipboard') and self._fallback_clipboard:
                self._clear_fallback()
        except Exception:
            pass
    
    def _clear_macos(self):
        """Clear clipboard on macOS"""
        try:
            import subprocess
            subprocess.run(self._clear_command, input=b'', check=True)
        except Exception:
            pass
    
    def _clear_windows(self):
        """Clear clipboard on Windows"""
        try:
            self._pyperclip.copy('')
        except Exception:
            pass
    
    def _clear_fallback(self):
        """Clear clipboard using fallback method"""
        try:
            self._pyperclip.copy('')
        except Exception:
            pass
    
    def cancel_auto_clear(self):
        """Cancel the auto-clear timer"""
        if self._clear_timer:
            self._clear_timer.cancel()
            self._clear_timer = None
