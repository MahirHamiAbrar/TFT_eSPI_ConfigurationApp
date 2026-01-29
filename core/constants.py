# ============================================================================
# Constants
# ============================================================================


DRIVERS = [
    ("ILI9341_DRIVER", "ILI9341 - Generic driver for common displays"),
    ("ILI9341_2_DRIVER", "ILI9341 v2 - Alternative ILI9341 driver"),
    ("ST7735_DRIVER", "ST7735 - Requires additional parameters"),
    ("ST7789_DRIVER", "ST7789 - Full configuration option"),
    ("ST7789_2_DRIVER", "ST7789 v2 - Minimal configuration"),
    ("ILI9163_DRIVER", "ILI9163 - Requires additional parameters"),
    ("S6D02A1_DRIVER", "S6D02A1"),
    ("RPI_ILI9486_DRIVER", "ILI9486 RPi - 20MHz maximum SPI"),
    ("HX8357D_DRIVER", "HX8357D"),
    ("ILI9481_DRIVER", "ILI9481"),
    ("ILI9486_DRIVER", "ILI9486"),
    ("ILI9488_DRIVER", "ILI9488 - WARNING: SDO issues on shared SPI"),
    ("R61581_DRIVER", "R61581"),
    ("RM68140_DRIVER", "RM68140"),
    ("ST7796_DRIVER", "ST7796"),
    ("SSD1351_DRIVER", "SSD1351"),
    ("SSD1963_480_DRIVER", "SSD1963 480px"),
    ("SSD1963_800_DRIVER", "SSD1963 800px"),
    ("SSD1963_800ALT_DRIVER", "SSD1963 800px ALT"),
    ("ILI9225_DRIVER", "ILI9225"),
    ("GC9A01_DRIVER", "GC9A01"),
]

ST7735_TYPES = [
    ("ST7735_INITB", "INITB"),
    ("ST7735_GREENTAB", "Green Tab"),
    ("ST7735_GREENTAB2", "Green Tab 2"),
    ("ST7735_GREENTAB3", "Green Tab 3"),
    ("ST7735_GREENTAB128", "Green Tab 128x128"),
    ("ST7735_GREENTAB160x80", "Green Tab 160x80 (BGR, inverted)"),
    ("ST7735_ROBOTLCD", "Robot LCD Arduino shields"),
    ("ST7735_REDTAB", "Red Tab"),
    ("ST7735_BLACKTAB", "Black Tab"),
    ("ST7735_REDTAB160x80", "Red Tab 160x80"),
]

COMMON_WIDTHS = [80, 128, 170, 172, 240, 320]
COMMON_HEIGHTS = [80, 128, 160, 240, 280, 320, 480]

SPI_FREQUENCIES = [
    1000000, 5000000, 10000000, 20000000, 27000000,
    40000000, 55000000, 80000000
]

FONTS = [
    ("LOAD_GLCD", "Font 1 - Adafruit 8px (~1820 bytes)"),
    ("LOAD_FONT2", "Font 2 - Small 16px (~3534 bytes)"),
    ("LOAD_FONT4", "Font 4 - Medium 26px (~5848 bytes)"),
    ("LOAD_FONT6", "Font 6 - Large 48px (~2666 bytes)"),
    ("LOAD_FONT7", "Font 7 - 7-segment 48px (~2438 bytes)"),
    ("LOAD_FONT8", "Font 8 - Large 75px (~3256 bytes)"),
    ("LOAD_FONT8N", "Font 8N - Narrower 75px"),
    ("LOAD_GFXFF", "FreeFonts - Adafruit GFX FF1-FF48"),
    ("SMOOTH_FONT", "Smooth Font - SPIFFS support (~20KB)"),
]

PIN_DEFINITIONS = [
    ("TFT_MISO", "MISO (Master In Slave Out)"),
    ("TFT_MOSI", "MOSI (Master Out Slave In)"),
    ("TFT_SCLK", "SCLK (Serial Clock)"),
    ("TFT_CS", "CS (Chip Select)"),
    ("TFT_DC", "DC (Data/Command)"),
    ("TFT_RST", "RST (Reset) - Use -1 for hardware reset"),
    ("TFT_BL", "BL (Backlight)"),
    ("TOUCH_CS", "Touch CS (Touch Chip Select)"),
    ("TOUCH_IRQ", "Touch IRQ (Touch Interrupt)"),
]

PARALLEL_PINS = [
    ("TFT_WR", "WR (Write strobe)"),
    ("TFT_RD", "RD (Read strobe)"),
    ("TFT_D0", "D0 (Data bit 0)"),
    ("TFT_D1", "D1 (Data bit 1)"),
    ("TFT_D2", "D2 (Data bit 2)"),
    ("TFT_D3", "D3 (Data bit 3)"),
    ("TFT_D4", "D4 (Data bit 4)"),
    ("TFT_D5", "D5 (Data bit 5)"),
    ("TFT_D6", "D6 (Data bit 6)"),
    ("TFT_D7", "D7 (Data bit 7)"),
]