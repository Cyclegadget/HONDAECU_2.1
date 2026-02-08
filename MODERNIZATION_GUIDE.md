# HondaECU Modernization Guide

## Overview
This guide helps you update the HondaECU application to work with modern Python (3.8+) and current library versions.

## System Requirements

### Python Version
- **Minimum**: Python 3.8
- **Recommended**: Python 3.11 or 3.12

### Operating Systems
- Windows 10/11 (with libusbK driver)
- Linux (Ubuntu 20.04+, Debian 11+, Fedora 36+)
- macOS 11+ (limited USB support)

## Installation Steps

### 1. Install Python Dependencies

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# For development
pip install -r requirements-dev.txt
```

### 2. Windows-Specific: Install libusbK Driver

1. Download Zadig from https://zadig.akeo.ie/
2. Run Zadig as administrator
3. Select your FTDI device
4. Choose "libusbK" as the driver
5. Click "Replace Driver" or "Install Driver"

### 3. Linux-Specific: Setup USB Permissions

```bash
# Copy udev rules
sudo cp misc/10-ftdi.rules /etc/udev/rules.d/

# Reload udev rules
sudo udevadm control --reload-rules
sudo udevadm trigger

# Add your user to dialout group
sudo usermod -a -G dialout $USER

# Log out and log back in for group changes to take effect
```

## Key Changes from Original Code

### 1. Python 2 to Python 3 Migration

**String/Bytes Handling:**
```python
# Old (Python 2)
ecmid = " ".join(["%02x" % i for i in value])

# New (Python 3)
ecmid = " ".join(f"{i:02x}" for i in value)
```

**Division:**
```python
# Old - may give integer division in Python 2
result = width / 2

# New - explicit integer division when needed
result = width // 2
```

**Print Statements:**
```python
# Old
print "message"

# New
print("message")
```

### 2. wxPython 3.x to 4.x Migration

**Import Changes:**
```python
# No changes needed for basic imports
import wx
```

**API Changes:**
```python
# Old
wx.NewId()

# New
wx.NewIdRef()  # or just wx.ID_ANY

# Old
font.SetPointSize(font.GetPointSize() * 1.5)

# New - need to cast to int
font.SetPointSize(int(font.GetPointSize() * 1.5))
```

**Event Binding:**
```python
# Lambda with proper variable capture
for i in range(10):
    # Wrong - all lambdas will use final value of i
    button.Bind(wx.EVT_BUTTON, lambda evt: self.OnClick(evt, i))
    
    # Correct - capture i's current value
    button.Bind(wx.EVT_BUTTON, lambda evt, idx=i: self.OnClick(evt, idx))
```

### 3. USB Library Updates

**PyUSB:**
- Old custom fork → Modern pyusb 1.2.1+
- No code changes required if using standard API

**PyFTDI:**
- Old custom fork → Modern pyftdi 0.54.0+
- Check for API changes in device initialization

### 4. Git Version Detection

**Old fragile approach:**
```python
import git

def get_version():
    r = git.repo.Repo(search_parent_directories=True)
    return r.git.describe("--tags")
```

**New robust approach:**
```python
import git

__VERSION__ = "3.0.0"

try:
    import git
    repo = git.Repo(search_parent_directories=True)
    __VERSION__ = repo.git.describe("--tags")
except (ImportError, git.InvalidGitRepositoryError, git.GitCommandError):
    # Fallback to static version
    pass
```

## Building Executable (PyInstaller)

### Windows Build

```bash
# Activate virtual environment
.venv\Scripts\activate

# Build with PyInstaller
python -m PyInstaller ^
    --noconsole ^
    --onefile ^
    --clean ^
    --add-binary "src/images/honda.ico;." ^
    --add-binary "src/images/*;images" ^
    --icon=src/images/honda.ico ^
    --name HondaECU ^
    src/__main__.py
```

### Linux Build

```bash
# Activate virtual environment
source .venv/bin/activate

# Build with PyInstaller
python -m PyInstaller \
    --noconsole \
    --onefile \
    --clean \
    --add-binary "src/images/honda.ico:." \
    --add-binary "src/images/*:images" \
    --icon=src/images/honda.ico \
    --name HondaECU \
    src/__main__.py
```

## Common Issues and Solutions

### Issue 1: "No module named 'eculib'"

**Problem**: Custom eculib dependency not found

**Solutions**:
1. Check if eculib repo is accessible
2. Install from git:
   ```bash
   pip install git+https://github.com/MCU-Innovations/eculib.git
   ```
3. Or install local copy:
   ```bash
   pip install -e /path/to/eculib
   ```

### Issue 2: wxPython installation fails

**Windows Solution**:
```bash
# Try pre-built wheel
pip install -U wxPython
```

**Linux Solution**:
```bash
# Install dependencies first
sudo apt-get install dpkg-dev build-essential libjpeg-dev libtiff-dev \
    libsdl1.2-dev libgstreamer-plugins-base1.0-dev libnotify-dev \
    freeglut3 freeglut3-dev libsm-dev libgtk-3-dev libwebkit2gtk-4.0-dev

pip install -U wxPython
```

### Issue 3: USB Device Not Detected

**Check**:
1. Device is connected
2. Driver installed (Windows: libusbK)
3. Permissions correct (Linux: udev rules)
4. Device not in use by another program

**Debug**:
```python
import usb.core
import usb.backend.libusb1

backend = usb.backend.libusb1.get_backend()
devices = usb.core.find(find_all=True, backend=backend)
for dev in devices:
    print(f"Found: {dev}")
```

### Issue 4: Import Error for pydispatcher

**Problem**: Module name changed

**Solution**:
```bash
# Install correct package
pip install PyDispatcher
```

## Testing the Application

### Basic Functionality Test

```python
# Run in development mode
python src/__main__.py --noredirect

# Show version
python src/__main__.py --version
```

### Test Without Hardware

```python
# Use the headless test script
python tools/headless_run.py
```

## Code Quality Tools

### Format Code with Black

```bash
black src/ --line-length 100
```

### Check Style with Flake8

```bash
flake8 src/ --max-line-length=100 --ignore=E203,W503
```

### Type Checking with mypy

```bash
mypy src/ --ignore-missing-imports
```

## Deployment Checklist

- [ ] All dependencies in requirements.txt
- [ ] Version number updated in version.py
- [ ] Icons and images included in build
- [ ] USB drivers documented for target OS
- [ ] Test on clean system
- [ ] Create installer (optional: NSIS for Windows, .deb for Linux)

## Migration Strategy

### Phase 1: Dependencies (Week 1)
1. Update all imports to use standard libraries
2. Test USB connectivity
3. Verify wxPython GUI renders correctly

### Phase 2: Code Modernization (Week 2)
4. Fix all Python 2/3 compatibility issues
5. Update f-strings and string formatting
6. Fix integer division

### Phase 3: Testing (Week 3)
7. Test all ECU operations
8. Test all panels (Flash, EEPROM, Data, DTC)
9. Test error handling

### Phase 4: Build and Deploy (Week 4)
10. Create executable with PyInstaller
11. Test on target systems
12. Document installation process

## Additional Resources

- [wxPython Migration Guide](https://docs.wxpython.org/MigrationGuide.html)
- [Python 2 to 3 Guide](https://docs.python.org/3/howto/pyporting.html)
- [PyUSB Documentation](https://github.com/pyusb/pyusb)
- [PyFTDI Documentation](https://eblot.github.io/pyftdi/)

## Support

For issues specific to:
- **USB/FTDI**: Check pyftdi and pyusb GitHub issues
- **wxPython**: wxPython mailing list or Discord
- **ECU Protocol**: Check eculib repository

## License

This modernization maintains the original GPL-3.0 license.
