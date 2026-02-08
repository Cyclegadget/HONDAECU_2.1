# HondaECU - Modernized Edition

A diagnostic and flashing tool for Honda ECUs, updated for Python 3.8+ and modern dependencies.

## What's New in v3.0

- ✅ Python 3.8+ support (Python 2.7 removed)
- ✅ Updated to wxPython 4.2+
- ✅ Modern pyusb and pyftdi libraries (no custom forks)
- ✅ Improved error handling and stability
- ✅ Better USB device detection
- ✅ Modernized build system (pyproject.toml)

## Quick Start

### Prerequisites

- Python 3.8 or higher (3.11 recommended)
- Windows 10/11, Linux (Ubuntu 20.04+), or macOS 11+
- FTDI-compatible USB adapter
- **Windows Only**: libusbK driver (see below)

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_ORG/HondaECU.git
cd HondaECU

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Windows: Install libusbK Driver

1. Download [Zadig](https://zadig.akeo.ie/)
2. Connect your FTDI adapter
3. Run Zadig as Administrator
4. Select your FTDI device from the dropdown
5. Choose "libusbK" as the target driver
6. Click "Replace Driver"

### Linux: Setup USB Permissions

```bash
# Copy udev rules
sudo cp misc/10-ftdi.rules /etc/udev/rules.d/

# Reload rules
sudo udevadm control --reload-rules
sudo udevadm trigger

# Add user to dialout group
sudo usermod -a -G dialout $USER

# Log out and back in for changes to take effect
```

## Running the Application

```bash
# With GUI
python src/__main__.py

# Without stdout/stderr redirection (for debugging)
python src/__main__.py --noredirect

# Show version
python src/__main__.py --version
```

## Features

### Flash ECU
- Read ECU firmware dumps
- Write modified firmware
- Support for .bin and .htf (HondaECU Tune File) formats
- Automatic checksum validation and fixing
- Recovery mode support

### EEPROM Management
- Read EEPROM data
- Write EEPROM data
- Format EEPROM (0x00 or 0xFF fill)

### Data Logging
- Real-time sensor monitoring
- Engine parameters (RPM, TPS, ECT, IAT, MAP, etc.)
- O2 sensor readings
- Adjustable display font sizes

### Trouble Codes
- Read diagnostic trouble codes (DTCs)
- View current and historical codes
- Clear trouble codes

## Supported ECUs

See [README.md](README.md) for the full compatibility table. Notable models include:

- CBR/CB 1000/600 series (2004-2018)
- CRF 250/450 series
- MSX 125
- Many more Honda motorcycles

## Building Executable

### Windows

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Build
pyinstaller --noconsole --onefile --icon=src/images/honda.ico --name HondaECU src/__main__.py
```

### Linux

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Build
pyinstaller --noconsole --onefile --icon=src/images/honda.ico --name HondaECU src/__main__.py
```

Binary will be in `dist/` directory.

## Development

### Code Style

```bash
# Format code
black src/ --line-length 100

# Check style
flake8 src/ --max-line-length=100 --ignore=E203,W503

# Type checking
mypy src/ --ignore-missing-imports
```

### Testing

```bash
# Run unit tests (if available)
pytest tests/

# Test without hardware
python tools/headless_run.py
```

## Troubleshooting

### USB Device Not Found

**Windows:**
- Ensure libusbK driver is installed (use Zadig)
- Check Device Manager for FTDI device
- Try a different USB port

**Linux:**
- Check udev rules are installed
- Verify user is in dialout group: `groups`
- Check USB device with: `lsusb`

**All Platforms:**
- Verify adapter is connected
- Close other programs using the adapter
- Try adapter in another application first

### ImportError: No module named 'eculib'

```bash
# Install from git
pip install git+https://github.com/MCU-Innovations/eculib.git
```

### wxPython Installation Fails

**Linux:**
```bash
# Install system dependencies
sudo apt-get install dpkg-dev build-essential libjpeg-dev \
    libtiff-dev libsdl1.2-dev libgstreamer-plugins-base1.0-dev \
    libnotify-dev freeglut3 freeglut3-dev libsm-dev libgtk-3-dev \
    libwebkit2gtk-4.0-dev

# Then retry pip install
pip install wxPython
```

## Hardware

The easiest way to connect to an ECU is using a USB-to-serial (TTL) converter and a serial-to-K-line converter.

### Recommended K-Line Interface

![K-line Interface](http://projects.gonzos.net/wp-content/uploads/2017/04/CTX-kline-interface-1024x514.png)

This schematic uses optocouplers to keep bike power isolated from your electronics.

### Bench Harness

If testing on a bench, you'll need a 2.5 amp power supply. A 2.0 amp supply may work but transfer rates will be slow and you may get CRC errors.

## Tuning Software

Compatible with:
- [TunerPro](http://www.tunerpro.net)
- [RomRaider](http://www.romraider.com)
- [OLS](https://www.evc.de/en/product/ols/software)

## Resources

- [PGM-FI Forum](http://forum.pgmfi.org/index.php)
- [Motorsport Electronics](http://www.motorsport-brix.de)
- [Gonzos Projects](https://gonzos.net/projects/ctx-obd)
- [OpenGarages Handbook](http://opengarages.org/handbook/ebook)

## License

This project is licensed under the GNU General Public License v3.0 - see [LICENSE](LICENSE) file for details.

## Credits

- Original HondaECU project
- MCU Innovations Inc.
- All contributors to the Honda tuning community

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Disclaimer

This software is for educational and research purposes. Modifying your ECU can:
- Void warranties
- Cause engine damage
- Violate emissions regulations
- Create safety hazards

Use at your own risk. Always backup your original ECU data before making changes.
