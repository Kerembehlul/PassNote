# 🔐 PassNote - Personal Password Notebook

A simple, secure, and local password manager built with Python and PySide6 (Qt).

## ✨ Features

- **🔒 Local Storage**: All passwords stored locally on your device
- **👁️ Show/Hide Passwords**: Toggle password visibility with one click
- **📋 Copy to Clipboard**: Quick password copying functionality
- **➕ Add New Passwords**: Simple form to add new password entries
- **📱 Cross-Platform**: Works on macOS, Windows, and Linux
- **🎨 Modern UI**: Clean, intuitive interface built with Qt

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/passnote.git
   cd passnote
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install PySide6
   ```

4. **Run the application**
   ```bash
   python qt_passnote.py
   ```

## 📖 Usage

### Adding Passwords
1. Click "Add Password" button
2. Enter a name for the password (e.g., "Gmail", "GitHub")
3. Enter your password
4. Optionally check "Show password" to verify
5. Click "Save"

### Viewing Passwords
1. Click "View Passwords" to see all stored passwords
2. Passwords are initially hidden with asterisks (*****)
3. Click "👁️ Show" to reveal the actual password
4. Click "🙈 Hide" to mask it again
5. Click "📋 Copy" to copy the password to your clipboard

## 🛠️ Development

### Project Structure
```
PassNote/
├── qt_passnote.py          # Main application (Qt/PySide6)
├── app/                    # Original Tkinter implementation
│   ├── __init__.py
│   ├── main.py
│   ├── auth.py
│   ├── ui.py
│   ├── crypto.py
│   ├── db.py
│   ├── biometrics.py
│   └── clipboard.py
├── simple_working_app.py   # Working Tkinter version
├── passnote_app.py         # Multi-page Tkinter version
├── requirements.txt        # Python dependencies
└── README.md
```

### Dependencies
- **PySide6**: Modern Qt bindings for Python
- **cryptography**: For future encryption features
- **appdirs**: Cross-platform application directories
- **pyobjc-core/pyobjc-framework-LocalAuthentication**: macOS Touch ID support
- **winsdk**: Windows Hello support

## 🔮 Future Features

- [ ] **Encryption**: AES encryption for stored passwords
- [ ] **Master Password**: Secure login with master password
- [ ] **Biometric Authentication**: Touch ID (macOS) / Windows Hello (Windows)
- [ ] **Search Functionality**: Find passwords quickly
- [ ] **Password Generation**: Generate strong passwords
- [ ] **Export/Import**: Backup and restore functionality
- [ ] **Categories**: Organize passwords by category

## 🛡️ Security Notes

⚠️ **Current Version**: This is a demo version without encryption. Passwords are stored in plain text in memory.

🔒 **Planned Security**: Future versions will include:
- AES-256 encryption for stored data
- Secure key derivation (scrypt)
- Master password protection
- Biometric authentication

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [PySide6](https://doc.qt.io/qtforpython/) (Qt for Python)
- Inspired by the need for a simple, local password manager
- Thanks to the Python and Qt communities for excellent tools

---

**Note**: This is a personal project for learning and local password management. For production use, consider established password managers with proven security track records.
