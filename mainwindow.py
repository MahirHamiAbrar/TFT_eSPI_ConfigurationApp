import os
import json
import shutil

from pathlib import Path
from typing import Optional
from datetime import datetime

from PyQt6.QtGui import QAction, QFont
from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, QLabel, QToolBar,
    QPushButton, QFileDialog, QMessageBox, QFrame, QTextEdit, QSplitter, QStatusBar, QDialog,
    QApplication, QComboBox
)

from core import (
    UserSetupParser, ParsedConfig, DRIVERS, ST7735_TYPES
)
from dialogs.preset_dialog import PresetDialog
from widgets.tabs import *
from styles import (
    get_theme_manager, Theme, ThemeTransition, AnimatedTabWidget
)

# ============================================================================
# Main Window
# ============================================================================

class TFTeSPIConfigApp(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("TFT_eSPI Configuration Tool")
        self.setMinimumSize(900, 700)
        
        self.parser = UserSetupParser()
        self.config: Optional[ParsedConfig] = None
        self.current_file: Optional[str] = None
        self.modified = False
        
        self.settings = QSettings("TFT_eSPI_Config", "ConfigApp")
        
        # Theme manager
        self.theme_manager = get_theme_manager()
        self.theme_manager.themeChanged.connect(self._on_theme_changed)
        
        self._setup_ui()
        self._setup_menu()
        self._setup_toolbar()
        self._setup_statusbar()
        
        # Restore window geometry
        geometry = self.settings.value("geometry")
        if geometry:
            self.restoreGeometry(geometry)
        
        # Load last file if available
        last_file = self.settings.value("last_file")
        if last_file and os.path.exists(last_file):
            self.load_file(last_file)
    
    def _setup_ui(self):
        """Setup the main UI."""
        central = QWidget()
        self.setCentralWidget(central)
        
        layout = QVBoxLayout(central)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(12)
        
        # File info bar
        file_bar = QHBoxLayout()
        self.file_label = QLabel("No file loaded")
        self.file_label.setObjectName("fileLabel")
        file_bar.addWidget(self.file_label)
        file_bar.addStretch()
        layout.addLayout(file_bar)
        
        # Tabs with animation
        self.tabs = AnimatedTabWidget()
        
        self.driver_tab = DriverTab()
        self.driver_tab.configChanged.connect(self._on_config_changed)
        self.tabs.addTab(self.driver_tab, "Driver & Display")
        
        self.pins_tab = PinsTab()
        self.pins_tab.configChanged.connect(self._on_config_changed)
        self.tabs.addTab(self.pins_tab, "Pins")
        
        self.fonts_tab = FontsTab()
        self.fonts_tab.configChanged.connect(self._on_config_changed)
        self.tabs.addTab(self.fonts_tab, "Fonts")
        
        self.spi_tab = SPITab()
        self.spi_tab.configChanged.connect(self._on_config_changed)
        self.tabs.addTab(self.spi_tab, "SPI & Advanced")
        
        self.preview_tab = PreviewTab()
        self.tabs.addTab(self.preview_tab, "Preview")
        
        # Connect tab change to refresh preview
        self.tabs.currentChanged.connect(self._on_tab_changed)
        
        layout.addWidget(self.tabs)
    
    def _setup_menu(self):
        """Setup the menu bar."""
        menubar = self.menuBar()
        
        if not menubar:
            print('[ INTERNAL ERROR ] No menubar found')
            return
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        if not file_menu:
            print("[ INTERNAL ERROR ] Can't add file-menu options")
            return
        
        open_action = QAction("&Open...", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        save_action = QAction("&Save", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)
        
        save_as_action = QAction("Save &As...", self)
        save_as_action.setShortcut("Ctrl+Shift+S")
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Presets menu
        presets_menu = menubar.addMenu("&Presets")
        
        if not presets_menu:
            print("[ INTERNAL ERROR ] Can't add presets-menu options")
            return
        
        save_preset_action = QAction("&Save Preset...", self)
        save_preset_action.triggered.connect(self.save_preset)
        presets_menu.addAction(save_preset_action)
        
        load_preset_action = QAction("&Load Preset...", self)
        load_preset_action.triggered.connect(self.load_preset)
        presets_menu.addAction(load_preset_action)
        
        presets_menu.addSeparator()
        
        # Built-in presets
        builtin_menu = presets_menu.addMenu("Built-in Presets")
        
        if not builtin_menu:
            print("[ INTERNAL ERROR ] Can't add builtins-menu options")
            return
        
        esp32_st7789_action = QAction("ESP32 + ST7789 240x280", self)
        esp32_st7789_action.triggered.connect(lambda: self.apply_builtin_preset("esp32_st7789"))
        builtin_menu.addAction(esp32_st7789_action)
        
        esp32_ili9341_action = QAction("ESP32 + ILI9341 320x240", self)
        esp32_ili9341_action.triggered.connect(lambda: self.apply_builtin_preset("esp32_ili9341"))
        builtin_menu.addAction(esp32_ili9341_action)
        
        esp8266_st7735_action = QAction("ESP8266 + ST7735 128x160", self)
        esp8266_st7735_action.triggered.connect(lambda: self.apply_builtin_preset("esp8266_st7735"))
        builtin_menu.addAction(esp8266_st7735_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("&Tools")
        
        if not tools_menu:
            print("[ INTERNAL ERROR ] Can't add tools-menu options")
            return
        
        validate_action = QAction("&Validate Configuration", self)
        validate_action.triggered.connect(self.validate_config)
        tools_menu.addAction(validate_action)
        
        backup_action = QAction("Create &Backup", self)
        backup_action.triggered.connect(self.create_backup)
        tools_menu.addAction(backup_action)
        
        tools_menu.addSeparator()
        
        diff_action = QAction("Show &Changes", self)
        diff_action.triggered.connect(self.show_changes)
        tools_menu.addAction(diff_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        if not help_menu:
            print("[ INTERNAL ERROR ] Can't add help-menu options")
            return
        
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        docs_action = QAction("TFT_eSPI &Documentation", self)
        docs_action.triggered.connect(self.open_docs)
        help_menu.addAction(docs_action)
    
    def _setup_toolbar(self):
        """Setup the toolbar."""
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        
        open_btn = QPushButton("📂 Open")
        open_btn.clicked.connect(self.open_file)
        toolbar.addWidget(open_btn)
        
        save_btn = QPushButton("💾 Save")
        save_btn.clicked.connect(self.save_file)
        toolbar.addWidget(save_btn)
        
        toolbar.addSeparator()
        
        validate_btn = QPushButton("✓ Validate")
        validate_btn.clicked.connect(self.validate_config)
        toolbar.addWidget(validate_btn)
        
        backup_btn = QPushButton("📋 Backup")
        backup_btn.clicked.connect(self.create_backup)
        toolbar.addWidget(backup_btn)
        
        # Add spacer
        spacer = QWidget()
        spacer.setFixedWidth(20)
        toolbar.addWidget(spacer)
        
        # Flexible spacer to push theme controls to the right
        flex_spacer = QWidget()
        flex_spacer.setSizePolicy(
            flex_spacer.sizePolicy().horizontalPolicy(),
            flex_spacer.sizePolicy().verticalPolicy()
        )
        from PyQt6.QtWidgets import QSizePolicy
        flex_spacer.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        toolbar.addWidget(flex_spacer)
        
        # Theme selector combo box
        toolbar.addWidget(QLabel("Theme:"))
        self.theme_combo = QComboBox()
        for theme in Theme:
            self.theme_combo.addItem(theme.display_name, theme)
        # Set current theme
        current_idx = list(Theme).index(self.theme_manager.current_theme)
        self.theme_combo.setCurrentIndex(current_idx)
        self.theme_combo.currentIndexChanged.connect(self._on_theme_combo_changed)
        self.theme_combo.setToolTip("Select application theme")
        toolbar.addWidget(self.theme_combo)
        
        toolbar.addWidget(QLabel("  "))  # Small spacer
        
        # Theme toggle button
        self.theme_btn = QPushButton()
        self.theme_btn.setObjectName("themeToggle")
        self._update_theme_button()
        self.theme_btn.clicked.connect(self._toggle_theme)
        self.theme_btn.setToolTip("Toggle light/dark variant")
        toolbar.addWidget(self.theme_btn)
    
    def _setup_statusbar(self):
        """Setup the status bar."""
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage("Ready")
    
    def _toggle_theme(self):
        """Toggle between light and dark variant of current theme."""
        self.theme_manager.toggle_theme()
    
    def _on_theme_combo_changed(self, index):
        """Handle theme selection from combo box."""
        theme = self.theme_combo.itemData(index)
        if theme and theme != self.theme_manager.current_theme:
            self.theme_manager.set_theme(theme)
    
    def _on_theme_changed(self, theme: Theme):
        """Handle theme change."""
        app = QApplication.instance()
        if app:
            new_stylesheet = self.theme_manager.get_stylesheet()
            ThemeTransition.animate_theme_change(self, new_stylesheet, duration=300)
        self._update_theme_button()
        # Update combo box if theme was changed from elsewhere
        current_idx = list(Theme).index(theme)
        if self.theme_combo.currentIndex() != current_idx:
            self.theme_combo.blockSignals(True)
            self.theme_combo.setCurrentIndex(current_idx)
            self.theme_combo.blockSignals(False)
    
    def _update_theme_button(self):
        """Update the theme button icon based on current theme."""
        if self.theme_manager.current_theme.is_dark:
            self.theme_btn.setText("☀️")
        else:
            self.theme_btn.setText("🌙")
    
    def _on_config_changed(self):
        """Called when configuration changes."""
        self.modified = True
        self._update_title()
    
    def _on_tab_changed(self, index):
        """Called when tab changes."""
        if self.tabs.widget(index) == self.preview_tab:
            self.update_preview()
    
    def _update_title(self):
        """Update the window title."""
        title = "TFT_eSPI Configuration Tool"
        if self.current_file:
            title += f" - {os.path.basename(self.current_file)}"
        if self.modified:
            title += " *"
        self.setWindowTitle(title)
    
    def open_file(self):
        """Open a User_Setup.h file."""
        if self.modified:
            reply = QMessageBox.question(
                self, "Unsaved Changes",
                "You have unsaved changes. Do you want to save before opening a new file?",
                QMessageBox.StandardButton.Save | 
                QMessageBox.StandardButton.Discard | 
                QMessageBox.StandardButton.Cancel
            )
            if reply == QMessageBox.StandardButton.Save:
                self.save_file()
            elif reply == QMessageBox.StandardButton.Cancel:
                return
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open User_Setup.h",
            self.settings.value("last_dir", ""),
            "Header Files (*.h);;All Files (*)"
        )
        
        if file_path:
            self.load_file(file_path)
    
    def load_file(self, file_path: str):
        """Load a configuration file."""
        try:
            self.config = self.parser.parse_file(file_path)
            self.current_file = file_path
            
            # Load into tabs
            self.driver_tab.load_config(self.config)
            self.pins_tab.load_config(self.config)
            self.fonts_tab.load_config(self.config)
            self.spi_tab.load_config(self.config)
            
            self.file_label.setText(f"File: {file_path}")
            self.modified = False
            self._update_title()
            
            # Save settings
            self.settings.setValue("last_file", file_path)
            self.settings.setValue("last_dir", os.path.dirname(file_path))
            
            self.statusbar.showMessage(f"Loaded: {file_path}", 5000)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load file:\n{e}")
    
    def save_file(self):
        """Save the current configuration."""
        if not self.current_file:
            self.save_file_as()
            return
        
        self._save_to_file(self.current_file)
    
    def save_file_as(self):
        """Save the configuration to a new file."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save User_Setup.h",
            self.current_file or self.settings.value("last_dir", ""),
            "Header Files (*.h);;All Files (*)"
        )
        
        if file_path:
            self._save_to_file(file_path)
            self.current_file = file_path
            self.file_label.setText(f"File: {file_path}")
    
    def _save_to_file(self, file_path: str):
        """Save configuration to the specified file."""
        if not self.config:
            QMessageBox.warning(self, "Warning", "No configuration loaded.")
            return
        
        try:
            # Apply all tab settings to config
            self.driver_tab.apply_config(self.config)
            self.pins_tab.apply_config(self.config)
            self.fonts_tab.apply_config(self.config)
            self.spi_tab.apply_config(self.config)
            
            # Generate content
            content = self.parser.generate_file_content(self.config)
            
            # Write to file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            self.modified = False
            self._update_title()
            self.statusbar.showMessage(f"Saved: {file_path}", 5000)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save file:\n{e}")
    
    def update_preview(self):
        """Update the preview tab."""
        if not self.config:
            self.preview_tab.set_content("No configuration loaded.")
            return
        
        # Apply settings to get current state
        self.driver_tab.apply_config(self.config)
        self.pins_tab.apply_config(self.config)
        self.fonts_tab.apply_config(self.config)
        self.spi_tab.apply_config(self.config)
        
        content = self.parser.generate_file_content(self.config)
        self.preview_tab.set_content(content)
    
    def save_preset(self):
        """Save current configuration as a preset."""
        if not self.config:
            QMessageBox.warning(self, "Warning", "No configuration loaded.")
            return
        
        name, ok = QFileDialog.getSaveFileName(
            self, "Save Preset",
            str(Path.home() / ".tft_espi_config" / "presets"),
            "JSON Files (*.json)"
        )
        
        if ok and name:
            try:
                # Apply settings
                self.driver_tab.apply_config(self.config)
                self.pins_tab.apply_config(self.config)
                self.fonts_tab.apply_config(self.config)
                self.spi_tab.apply_config(self.config)
                
                # Create preset data
                preset = {}
                for name_key, option in self.config.options.items():
                    preset[name_key] = {
                        "enabled": option.enabled,
                        "value": option.value
                    }
                
                # Ensure directory exists
                Path(name).parent.mkdir(parents=True, exist_ok=True)
                
                with open(name, 'w') as f:
                    json.dump(preset, f, indent=2)
                
                self.statusbar.showMessage(f"Preset saved: {name}", 5000)
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save preset:\n{e}")
    
    def load_preset(self):
        """Load a configuration preset."""
        dialog = PresetDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            preset_path = dialog.get_selected_preset()
            if preset_path:
                self._apply_preset_file(preset_path)
    
    def _apply_preset_file(self, preset_path: str):
        """Apply a preset file to the current configuration."""
        if not self.config:
            QMessageBox.warning(self, "Warning", "Please load a configuration file first.")
            return
        
        try:
            with open(preset_path, 'r') as f:
                preset = json.load(f)
            
            for name, data in preset.items():
                if name in self.config.options:
                    self.config.options[name].enabled = data.get("enabled", False)
                    if "value" in data and data["value"] is not None:
                        self.config.options[name].value = data["value"]
            
            # Reload tabs
            self.driver_tab.load_config(self.config)
            self.pins_tab.load_config(self.config)
            self.fonts_tab.load_config(self.config)
            self.spi_tab.load_config(self.config)
            
            self.modified = True
            self._update_title()
            self.statusbar.showMessage(f"Preset loaded: {preset_path}", 5000)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load preset:\n{e}")
    
    def apply_builtin_preset(self, preset_name: str):
        """Apply a built-in preset."""
        if not self.config:
            QMessageBox.warning(self, "Warning", "Please load a configuration file first.")
            return
        
        presets = {
            "esp32_st7789": {
                "ST7789_DRIVER": {"enabled": True},
                "TFT_WIDTH": {"enabled": True, "value": "240"},
                "TFT_HEIGHT": {"enabled": True, "value": "280"},
                "TFT_RGB_ORDER": {"enabled": True, "value": "TFT_BGR"},
                "TFT_INVERSION_ON": {"enabled": True},
                "SPI_FREQUENCY": {"enabled": True, "value": "40000000"},
                "USE_HSPI_PORT": {"enabled": True},
            },
            "esp32_ili9341": {
                "ILI9341_DRIVER": {"enabled": True},
                "TFT_WIDTH": {"enabled": True, "value": "240"},
                "TFT_HEIGHT": {"enabled": True, "value": "320"},
                "TFT_RGB_ORDER": {"enabled": True, "value": "TFT_BGR"},
                "SPI_FREQUENCY": {"enabled": True, "value": "40000000"},
            },
            "esp8266_st7735": {
                "ST7735_DRIVER": {"enabled": True},
                "ST7735_BLACKTAB": {"enabled": True},
                "TFT_WIDTH": {"enabled": True, "value": "128"},
                "TFT_HEIGHT": {"enabled": True, "value": "160"},
                "SPI_FREQUENCY": {"enabled": True, "value": "27000000"},
            },
        }
        
        if preset_name in presets:
            # First disable all drivers
            for driver_id, _ in DRIVERS:
                if driver_id in self.config.options:
                    self.config.options[driver_id].enabled = False
            for type_id, _ in ST7735_TYPES:
                if type_id in self.config.options:
                    self.config.options[type_id].enabled = False
            
            # Apply preset
            preset = presets[preset_name]
            for name, data in preset.items():
                if name in self.config.options:
                    self.config.options[name].enabled = data.get("enabled", False)
                    if "value" in data:
                        self.config.options[name].value = data["value"]
            
            # Reload tabs
            self.driver_tab.load_config(self.config)
            self.pins_tab.load_config(self.config)
            self.fonts_tab.load_config(self.config)
            self.spi_tab.load_config(self.config)
            
            self.modified = True
            self._update_title()
            self.statusbar.showMessage(f"Applied preset: {preset_name}", 5000)
    
    def validate_config(self):
        """Validate the current configuration."""
        if not self.config:
            QMessageBox.warning(self, "Warning", "No configuration loaded.")
            return
        
        # Apply settings first
        self.driver_tab.apply_config(self.config)
        self.pins_tab.apply_config(self.config)
        self.fonts_tab.apply_config(self.config)
        self.spi_tab.apply_config(self.config)
        
        issues = []
        warnings = []
        
        # Check driver
        driver_found = False
        for driver_id, _ in DRIVERS:
            if driver_id in self.config.options and self.config.options[driver_id].enabled:
                driver_found = True
                break
        if not driver_found:
            issues.append("No display driver selected!")
        
        # Check essential pins
        essential_pins = ["TFT_DC", "TFT_CS"]
        for pin in essential_pins:
            if pin in self.config.options:
                opt = self.config.options[pin]
                if not opt.enabled or not opt.value:
                    warnings.append(f"{pin} is not defined (may be okay if using overlap mode)")
        
        # Check SPI frequency
        if "SPI_FREQUENCY" in self.config.options:
            opt = self.config.options["SPI_FREQUENCY"]
            if opt.enabled and opt.value:
                try:
                    freq = int(opt.value)
                    if freq > 80000000:
                        warnings.append(f"SPI frequency {freq/1000000}MHz is very high and may cause issues")
                except ValueError:
                    issues.append("Invalid SPI frequency value")
        
        # Check display dimensions
        for dim in ["TFT_WIDTH", "TFT_HEIGHT"]:
            if dim in self.config.options:
                opt = self.config.options[dim]
                if opt.enabled and opt.value:
                    try:
                        val = int(opt.value)
                        if val <= 0 or val > 1024:
                            issues.append(f"Invalid {dim} value: {val}")
                    except ValueError:
                        issues.append(f"Invalid {dim} value")
        
        # Build result message
        if issues or warnings:
            msg = ""
            if issues:
                msg += "Issues:\n" + "\n".join(f"  ❌ {i}" for i in issues) + "\n\n"
            if warnings:
                msg += "Warnings:\n" + "\n".join(f"  ⚠️ {w}" for w in warnings)
            
            QMessageBox.warning(self, "Validation Results", msg)
        else:
            QMessageBox.information(self, "Validation Results", "✅ Configuration looks good!")
    
    def create_backup(self):
        """Create a backup of the current file."""
        if not self.current_file:
            QMessageBox.warning(self, "Warning", "No file loaded to backup.")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{self.current_file}.backup_{timestamp}"
        
        try:
            shutil.copy2(self.current_file, backup_path)
            QMessageBox.information(
                self, "Backup Created",
                f"Backup saved to:\n{backup_path}"
            )
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create backup:\n{e}")
    
    def show_changes(self):
        """Show changes between original and current configuration."""
        if not self.config or not self.current_file:
            QMessageBox.warning(self, "Warning", "No configuration loaded.")
            return
        
        # Apply current settings
        self.driver_tab.apply_config(self.config)
        self.pins_tab.apply_config(self.config)
        self.fonts_tab.apply_config(self.config)
        self.spi_tab.apply_config(self.config)
        
        # Read original file
        try:
            with open(self.current_file, 'r') as f:
                original = f.read()
        except:
            original = ""
        
        current = self.parser.generate_file_content(self.config)
        
        if original == current:
            QMessageBox.information(self, "Changes", "No changes from the saved file.")
            return
        
        # Simple diff display
        dialog = QDialog(self)
        dialog.setWindowTitle("Changes")
        dialog.setMinimumSize(800, 600)
        
        layout = QVBoxLayout(dialog)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        orig_text = QTextEdit()
        orig_text.setReadOnly(True)
        orig_text.setPlainText(original)
        orig_text.setFont(QFont("Monospace", 9))
        
        curr_text = QTextEdit()
        curr_text.setReadOnly(True)
        curr_text.setPlainText(current)
        curr_text.setFont(QFont("Monospace", 9))
        
        orig_frame = QFrame()
        orig_layout = QVBoxLayout(orig_frame)
        orig_layout.addWidget(QLabel("Original:"))
        orig_layout.addWidget(orig_text)
        
        curr_frame = QFrame()
        curr_layout = QVBoxLayout(curr_frame)
        curr_layout.addWidget(QLabel("Current:"))
        curr_layout.addWidget(curr_text)
        
        splitter.addWidget(orig_frame)
        splitter.addWidget(curr_frame)
        
        layout.addWidget(splitter)
        
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)
        
        dialog.exec()
    
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self, "About TFT_eSPI Configuration Tool",
            "<h2>TFT_eSPI Configuration Tool</h2>"
            "<p>Version 1.0</p>"
            "<p>A graphical tool for configuring TFT_eSPI library User_Setup.h files.</p>"
            "<p>Features:</p>"
            "<ul>"
            "<li>Parse and edit User_Setup.h files</li>"
            "<li>Configure drivers, pins, fonts, and SPI settings</li>"
            "<li>Save and load configuration presets</li>"
            "<li>Validate configurations</li>"
            "<li>Create backups</li>"
            "</ul>"
            "<p>For TFT_eSPI library by Bodmer</p>"
        )
    
    def open_docs(self):
        """Open TFT_eSPI documentation."""
        import webbrowser
        webbrowser.open("https://github.com/Bodmer/TFT_eSPI")
    
    def closeEvent(self, event):
        """Handle window close event."""
        if self.modified:
            reply = QMessageBox.question(
                self, "Unsaved Changes",
                "You have unsaved changes. Do you want to save before exiting?",
                QMessageBox.StandardButton.Save | 
                QMessageBox.StandardButton.Discard | 
                QMessageBox.StandardButton.Cancel
            )
            if reply == QMessageBox.StandardButton.Save:
                self.save_file()
            elif reply == QMessageBox.StandardButton.Cancel:
                event.ignore()
                return
        
        # Save window geometry
        self.settings.setValue("geometry", self.saveGeometry())
        event.accept()
