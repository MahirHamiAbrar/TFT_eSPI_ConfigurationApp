# TFT_eSPI Configuration Tool

A PyQt6-based GUI application for configuring TFT_eSPI `User_Setup.h` files dynamically.

## Features

### 📺 Driver & Display Configuration
- Select from all supported TFT drivers (ILI9341, ST7789, ST7735, GC9A01, etc.)
- Configure display dimensions (width/height)
- Set color order (RGB/BGR)
- Enable/disable color inversion
- Choose interface mode (SPI, 8-bit parallel, 16-bit parallel)
- ST7735 specific tab options (GREENTAB, REDTAB, etc.)

### 📌 Pin Configuration
- Configure all SPI pins (MISO, MOSI, SCLK, CS, DC, RST)
- Enable/disable touch screen pins (TOUCH_CS, TOUCH_IRQ)
- Backlight pin configuration
- Parallel interface pins for 8-bit mode
- HSPI/VSPI port selection for ESP32

### 🔤 Font Configuration
- Enable/disable individual fonts
- Quick select buttons (All, None, Minimal)
- Shows FLASH memory usage for each font

### ⚡ SPI & Advanced Settings
- Set SPI frequencies (main, read, touch)
- RP2040 PIO interface options
- STM32 optimization settings
- SPI transaction support

### 🎨 Modern UI & Theming
- **Dark & Light Themes**: Toggle between professional dark and light color schemes
- **Smooth Animations**: Fade transitions between tabs and theme changes
- **Eye-Soothing Colors**: Carefully selected color palettes based on modern design principles
- **Professional Typography**: Uses Inter/Segoe UI fonts for optimal readability
- **Theme Persistence**: Your preferred theme is saved between sessions

### 🛠️ Additional Features
- **Live Preview**: See the generated configuration in real-time
- **Configuration Validation**: Check for common issues and misconfigurations
- **Presets**: Save and load configuration presets
- **Built-in Presets**: Quick setups for common configurations:
  - ESP32 + ST7789 240x280
  - ESP32 + ILI9341 320x240
  - ESP8266 + ST7735 128x160
- **Backup Creation**: Create timestamped backups before saving
- **Change Diff Viewer**: Compare current changes with saved file
- **Syntax Highlighted Preview**: Theme-aware C++ syntax highlighting

## Installation

1. Install Python 3.8 or higher

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python tft_espi_config.py
   ```

## Usage

1. **Open a User_Setup.h file**: File → Open (Ctrl+O)
2. **Configure settings**: Use the tabs to modify driver, pins, fonts, and SPI settings
3. **Preview changes**: Switch to the Preview tab to see the generated file
4. **Validate**: Tools → Validate Configuration to check for issues
5. **Save**: File → Save (Ctrl+S)

### Working with Presets

**Save a preset:**
1. Configure your settings
2. Presets → Save Preset
3. Choose a name and location

**Load a preset:**
1. Open a User_Setup.h file first
2. Presets → Load Preset
3. Select a preset from the list

**Apply built-in preset:**
1. Open a User_Setup.h file
2. Presets → Built-in Presets → Select desired preset

## Screenshots

The application features a tabbed interface:

- **Driver & Display Tab**: Configure display driver and dimensions
- **Pins Tab**: Set up GPIO pin assignments
- **Fonts Tab**: Select which fonts to include
- **SPI & Advanced Tab**: Configure SPI frequencies and MCU-specific options
- **Preview Tab**: View the complete generated configuration

## Supported Drivers

- ILI9341 / ILI9341_2
- ST7735 (with all tab variants)
- ST7789 / ST7789_2
- ILI9163
- S6D02A1
- ILI9486 (RPi and standard)
- HX8357D
- ILI9481
- ILI9488
- R61581
- RM68140
- ST7796
- SSD1351
- SSD1963 (480/800)
- ILI9225
- GC9A01

## Requirements

- Python 3.8+
- PyQt6 6.4.0+

## License

MIT License - Feel free to use and modify for your projects.

## Links

- [TFT_eSPI Library](https://github.com/Bodmer/TFT_eSPI)
- [TFT_eSPI Setup Guide](https://github.com/Bodmer/TFT_eSPI/blob/master/User_Setup.h)
