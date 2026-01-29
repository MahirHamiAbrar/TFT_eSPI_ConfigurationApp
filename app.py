"""
TFT_eSPI Configuration Tool
A PyQt6-based GUI application for configuring TFT_eSPI User_Setup.h files.
"""

import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont, QFontDatabase
from mainwindow import TFTeSPIConfigApp
from styles import apply_theme, get_theme_manager

# ============================================================================
# Entry Point
# ============================================================================

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("TFT_eSPI Config")
    app.setOrganizationName("TFT_eSPI_Config")
    
    # Set application style
    app.setStyle("Fusion")
    
    # Apply theme
    apply_theme(app)
    
    window = TFTeSPIConfigApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
