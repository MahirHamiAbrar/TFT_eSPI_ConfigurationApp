from typing import Dict

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (
    QGroupBox, QLabel, QComboBox, QCheckBox, QScrollArea,
    QWidget, QVBoxLayout, QHBoxLayout, QSpinBox, QGridLayout,
)

from widgets.pin_config_widget import PinConfigWidget
from core import PIN_DEFINITIONS, PARALLEL_PINS, ParsedConfig
# from ..pin_config_widget import PinConfigWidget
# from ...core import PIN_DEFINITIONS, PARALLEL_PINS, ParsedConfig

class PinsTab(QScrollArea):
    """Tab for pin configuration."""
    
    configChanged = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        
        content = QWidget()
        layout = QVBoxLayout(content)
        
        # SPI Port selection
        port_group = QGroupBox("SPI Port Configuration")
        port_layout = QVBoxLayout(port_group)
        
        self.use_hspi_cb = QCheckBox("Use HSPI Port (ESP32)")
        self.use_hspi_cb.stateChanged.connect(self.configChanged.emit)
        port_layout.addWidget(self.use_hspi_cb)
        
        spi_port_layout = QHBoxLayout()
        spi_port_layout.addWidget(QLabel("TFT SPI Port:"))
        self.spi_port_spin = QSpinBox()
        self.spi_port_spin.setRange(0, 2)
        self.spi_port_spin.valueChanged.connect(self.configChanged.emit)
        spi_port_layout.addWidget(self.spi_port_spin)
        spi_port_layout.addStretch()
        port_layout.addLayout(spi_port_layout)
        
        layout.addWidget(port_group)
        
        # SPI Pins
        spi_group = QGroupBox("SPI Pins")
        spi_layout = QVBoxLayout(spi_group)
        
        self.pin_widgets: Dict[str, PinConfigWidget] = {}
        for pin_name, pin_desc in PIN_DEFINITIONS:
            widget = PinConfigWidget(pin_name, pin_desc)
            widget.valueChanged.connect(self.configChanged.emit)
            self.pin_widgets[pin_name] = widget
            spi_layout.addWidget(widget)
        
        layout.addWidget(spi_group)
        
        # Parallel Pins
        parallel_group = QGroupBox("Parallel Interface Pins (8-bit)")
        parallel_group.setCheckable(True)
        parallel_group.setChecked(False)
        parallel_layout = QVBoxLayout(parallel_group)
        
        self.parallel_pin_widgets: Dict[str, PinConfigWidget] = {}
        for pin_name, pin_desc in PARALLEL_PINS:
            widget = PinConfigWidget(pin_name, pin_desc)
            widget.valueChanged.connect(self.configChanged.emit)
            self.parallel_pin_widgets[pin_name] = widget
            parallel_layout.addWidget(widget)
        
        self.parallel_group = parallel_group
        layout.addWidget(parallel_group)
        
        # Backlight configuration
        bl_group = QGroupBox("Backlight Configuration")
        bl_layout = QGridLayout(bl_group)
        
        bl_layout.addWidget(QLabel("Backlight ON Level:"), 0, 0)
        self.bl_level_combo = QComboBox()
        self.bl_level_combo.addItem("HIGH", "HIGH")
        self.bl_level_combo.addItem("LOW", "LOW")
        self.bl_level_combo.currentIndexChanged.connect(self.configChanged.emit)
        bl_layout.addWidget(self.bl_level_combo, 0, 1)
        
        layout.addWidget(bl_group)
        
        layout.addStretch()
        self.setWidget(content)
    
    def load_config(self, config: ParsedConfig):
        """Load configuration into the tab."""
        # HSPI
        self.use_hspi_cb.setChecked(
            "USE_HSPI_PORT" in config.options and config.options["USE_HSPI_PORT"].enabled
        )
        
        # SPI Port
        if "TFT_SPI_PORT" in config.options and config.options["TFT_SPI_PORT"].enabled:
            try:
                self.spi_port_spin.setValue(int(config.options["TFT_SPI_PORT"].value or "0"))
            except ValueError:
                pass
        
        # SPI Pins
        for pin_name, widget in self.pin_widgets.items():
            if pin_name in config.options:
                widget.set_config(config.options[pin_name])
            else:
                widget.set_config(None)
        
        # Parallel pins
        for pin_name, widget in self.parallel_pin_widgets.items():
            if pin_name in config.options:
                widget.set_config(config.options[pin_name])
            else:
                widget.set_config(None)
        
        # Backlight level
        if "TFT_BACKLIGHT_ON" in config.options and config.options["TFT_BACKLIGHT_ON"].enabled:
            value = config.options["TFT_BACKLIGHT_ON"].value
            index = self.bl_level_combo.findData(value)
            if index >= 0:
                self.bl_level_combo.setCurrentIndex(index)
    
    def apply_config(self, config: ParsedConfig):
        """Apply tab settings to the configuration."""
        # HSPI
        if "USE_HSPI_PORT" in config.options:
            config.options["USE_HSPI_PORT"].enabled = self.use_hspi_cb.isChecked()
        
        # SPI Port
        if "TFT_SPI_PORT" in config.options:
            config.options["TFT_SPI_PORT"].value = str(self.spi_port_spin.value())
        
        # SPI Pins
        for pin_name, widget in self.pin_widgets.items():
            if pin_name in config.options:
                enabled, value = widget.get_config()
                config.options[pin_name].enabled = enabled
                if value is not None:
                    config.options[pin_name].value = value
        
        # Parallel pins
        for pin_name, widget in self.parallel_pin_widgets.items():
            if pin_name in config.options:
                enabled, value = widget.get_config()
                config.options[pin_name].enabled = enabled and self.parallel_group.isChecked()
                if value is not None:
                    config.options[pin_name].value = value
        
        # Backlight level
        if "TFT_BACKLIGHT_ON" in config.options:
            config.options["TFT_BACKLIGHT_ON"].value = self.bl_level_combo.currentData()

__all__ = [
    "PinsTab",
]
