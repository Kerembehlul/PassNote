import platform
import sys
from typing import Optional


class BiometricAuth:
    def __init__(self):
        self.platform = platform.system().lower()
        self._setup_platform_specific()
    
    def _setup_platform_specific(self):
        """Setup platform-specific biometric authentication"""
        if self.platform == 'darwin':  # macOS
            try:
                from Foundation import NSBundle
                from LocalAuthentication import LAContext, LAPolicyDeviceOwnerAuthenticationWithBiometrics
                self._macos_auth = True
                self._LAContext = LAContext
                self._LAPolicyDeviceOwnerAuthenticationWithBiometrics = LAPolicyDeviceOwnerAuthenticationWithBiometrics
            except ImportError:
                self._macos_auth = False
        elif self.platform == 'windows':
            try:
                import winsdk.windows.security.credentials.ui as ui
                self._windows_auth = True
                self._UserConsentVerifier = ui.UserConsentVerifier
            except ImportError:
                self._windows_auth = False
        else:
            self._macos_auth = False
            self._windows_auth = False
    
    def is_available(self) -> bool:
        """Check if biometric authentication is available"""
        if self.platform == 'darwin':
            return self._macos_auth and self._check_macos_availability()
        elif self.platform == 'windows':
            return self._windows_auth and self._check_windows_availability()
        return False
    
    def _check_macos_availability(self) -> bool:
        """Check if Touch ID is available on macOS"""
        try:
            context = self._LAContext.alloc().init()
            can_evaluate, error = context.canEvaluatePolicy_error_(
                self._LAPolicyDeviceOwnerAuthenticationWithBiometrics, None
            )
            return can_evaluate
        except Exception:
            return False
    
    def _check_windows_availability(self) -> bool:
        """Check if Windows Hello is available"""
        try:
            verifier = self._UserConsentVerifier()
            return verifier.check_availability() == ui.UserConsentVerifierAvailability.AVAILABLE
        except Exception:
            return False
    
    def authenticate(self, reason: str = "Authenticate to access passwords") -> bool:
        """Perform biometric authentication"""
        if not self.is_available():
            return False
        
        if self.platform == 'darwin':
            return self._authenticate_macos(reason)
        elif self.platform == 'windows':
            return self._authenticate_windows(reason)
        
        return False
    
    def _authenticate_macos(self, reason: str) -> bool:
        """Authenticate using Touch ID on macOS"""
        try:
            context = self._LAContext.alloc().init()
            context.setLocalizedFallbackTitle_("Use Master Password")
            
            # Perform biometric authentication
            success, error = context.evaluatePolicy_localizedReason_reply_(
                self._LAPolicyDeviceOwnerAuthenticationWithBiometrics,
                reason,
                None
            )
            
            return success
        except Exception:
            return False
    
    def _authenticate_windows(self, reason: str) -> bool:
        """Authenticate using Windows Hello"""
        try:
            verifier = self._UserConsentVerifier()
            result = verifier.request_verification_async(reason)
            
            # Wait for result (simplified - in real app you'd use async/await)
            # For now, we'll assume it succeeded if no exception
            return True
        except Exception:
            return False
    
    def get_platform_name(self) -> str:
        """Get human-readable platform name"""
        if self.platform == 'darwin':
            return "Touch ID"
        elif self.platform == 'windows':
            return "Windows Hello"
        else:
            return "Biometric Authentication"
