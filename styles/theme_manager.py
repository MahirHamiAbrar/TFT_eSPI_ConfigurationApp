"""
Theme Manager for TFT_eSPI Configuration Tool
Provides modern, professional themes with smooth animations
"""

import os
from enum import Enum
from typing import Dict, Any
from pathlib import Path
from PyQt6.QtCore import QSettings, QPropertyAnimation, QEasingCurve, QObject, pyqtSignal
from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtGui import QFont, QFontDatabase


class Theme(Enum):
    """Available themes with their QSS file mappings."""
    RED_BLACK_DARK = "red-black-dark"
    RED_BLACK_LIGHT = "red-black-light"
    BLUE_BLACK_DARK = "blue-black-dark"
    BLUE_BLACK_LIGHT = "blue-black-light"
    LEGACY_DARK = "legacy-dark"
    LEGACY_LIGHT = "legacy-light"
    
    @property
    def display_name(self) -> str:
        """Get human-readable theme name."""
        names = {
            Theme.RED_BLACK_DARK: "Red OLED Dark",
            Theme.RED_BLACK_LIGHT: "Red Light",
            Theme.BLUE_BLACK_DARK: "Blue OLED Dark",
            Theme.BLUE_BLACK_LIGHT: "Blue Light",
            Theme.LEGACY_DARK: "Legacy Dark",
            Theme.LEGACY_LIGHT: "Legacy Light",
        }
        return names[self]
    
    @property
    def is_dark(self) -> bool:
        """Check if theme is dark."""
        return "dark" in self.value


# For backward compatibility
class ThemeType(Enum):
    LIGHT = "light"
    DARK = "dark"


class ThemeManager(QObject):
    """Manages application theming by loading from QSS files."""
    
    themeChanged = pyqtSignal(Theme)
    
    def __init__(self):
        super().__init__()
        self.settings = QSettings("TFT_eSPI_Config", "ConfigApp")
        self._current_theme = self._load_saved_theme()
        self._setup_fonts()
        self._themes_dir = Path(__file__).parent.parent / "themes"
        
    def _setup_fonts(self):
        """Setup professional fonts."""
        # Try to load modern fonts
        self.font_family = "Inter"
        self.font_mono = "JetBrains Mono"
        
        # Check if fonts are available, otherwise use fallbacks
        available_families = QFontDatabase.families()
        
        if "Inter" not in available_families:
            # Fallback chain for sans-serif
            for fallback in ["-apple-system", "BlinkMacSystemFont", "Segoe UI", "SF Pro Display", "Helvetica Neue", "Arial"]:
                if fallback in available_families:
                    self.font_family = fallback
                    break
            else:
                self.font_family = "sans-serif"
        
        if "JetBrains Mono" not in available_families:
            # Fallback chain for monospace
            for fallback in ["SF Mono", "Cascadia Code", "Fira Code", "Source Code Pro", "Consolas", "Monaco"]:
                if fallback in available_families:
                    self.font_mono = fallback
                    break
            else:
                self.font_mono = "monospace"
    
    def _load_saved_theme(self) -> Theme:
        """Load the saved theme preference."""
        saved = self.settings.value("theme", "red-black-dark")
        try:
            return Theme(saved)
        except ValueError:
            return Theme.RED_BLACK_DARK
    
    @property
    def current_theme(self) -> Theme:
        return self._current_theme
    
    def get_all_themes(self) -> list[Theme]:
        """Get list of all available themes."""
        return list(Theme)
    
    def get_dark_themes(self) -> list[Theme]:
        """Get list of dark themes."""
        return [t for t in Theme if t.is_dark]
    
    def get_light_themes(self) -> list[Theme]:
        """Get list of light themes."""
        return [t for t in Theme if not t.is_dark]
    
    def toggle_theme(self):
        """Toggle between dark and light variant of current theme family."""
        # Map themes to their counterparts
        toggle_map = {
            Theme.RED_BLACK_DARK: Theme.RED_BLACK_LIGHT,
            Theme.RED_BLACK_LIGHT: Theme.RED_BLACK_DARK,
            Theme.BLUE_BLACK_DARK: Theme.BLUE_BLACK_LIGHT,
            Theme.BLUE_BLACK_LIGHT: Theme.BLUE_BLACK_DARK,
            Theme.LEGACY_DARK: Theme.LEGACY_LIGHT,
            Theme.LEGACY_LIGHT: Theme.LEGACY_DARK,
        }
        new_theme = toggle_map.get(self._current_theme, Theme.RED_BLACK_DARK)
        self.set_theme(new_theme)
    
    def set_theme(self, theme: Theme):
        """Set the application theme."""
        self._current_theme = theme
        self.settings.setValue("theme", theme.value)
        self.themeChanged.emit(theme)
    
    def get_stylesheet(self) -> str:
        """Load the stylesheet from QSS file for the current theme."""
        qss_file = self._themes_dir / f"{self._current_theme.value}.qss"
        
        if not qss_file.exists():
            print(f"Warning: Theme file not found: {qss_file}")
            # Fallback to legacy dark
            qss_file = self._themes_dir / "legacy-dark.qss"
        
        try:
            with open(qss_file, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error loading theme file {qss_file}: {e}")
            return ""


# Global theme manager instance
_theme_manager: ThemeManager | None = None


def get_theme_manager() -> ThemeManager:
    """Get the global theme manager instance."""
    global _theme_manager
    if _theme_manager is None:
        _theme_manager = ThemeManager()
    return _theme_manager


def apply_theme(app: QApplication):
    """Apply the current theme to the application."""
    tm = get_theme_manager()
    app.setStyleSheet(tm.get_stylesheet())
    
    # Set application font
    font = QFont(tm.font_family, 13)
    app.setFont(font)

