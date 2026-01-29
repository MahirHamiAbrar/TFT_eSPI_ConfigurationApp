from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (
    QLabel, QComboBox, QCheckBox, QScrollArea,
    QWidget, QVBoxLayout, QGridLayout, QGroupBox,
)

from widgets.driver_selector_widget import DriverSelectorWidget
from core import (
    DRIVERS, ST7735_TYPES, 
    COMMON_HEIGHTS, COMMON_WIDTHS, ParsedConfig
)
# from ..driver_selector_widget import DriverSelectorWidget
# from ...core import (
#     DRIVERS, ST7735_TYPES, 
#     COMMON_HEIGHTS, COMMON_WIDTHS, ParsedConfig
# )

class DriverTab(QScrollArea):
    """Tab for driver and display configuration."""
    
    configChanged = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        
        content = QWidget()
        layout = QVBoxLayout(content)
        
        # Driver selection
        self.driver_widget = DriverSelectorWidget()
        self.driver_widget.driverChanged.connect(self.configChanged.emit)
        layout.addWidget(self.driver_widget)
        
        # Display dimensions
        dim_group = QGroupBox("Display Dimensions")
        dim_layout = QGridLayout(dim_group)
        
        dim_layout.addWidget(QLabel("Width:"), 0, 0)
        self.width_combo = QComboBox()
        self.width_combo.setEditable(True)
        for w in COMMON_WIDTHS:
            self.width_combo.addItem(str(w))
        self.width_combo.currentTextChanged.connect(self.configChanged.emit)
        dim_layout.addWidget(self.width_combo, 0, 1)
        
        dim_layout.addWidget(QLabel("Height:"), 0, 2)
        self.height_combo = QComboBox()
        self.height_combo.setEditable(True)
        for h in COMMON_HEIGHTS:
            self.height_combo.addItem(str(h))
        self.height_combo.currentTextChanged.connect(self.configChanged.emit)
        dim_layout.addWidget(self.height_combo, 0, 3)
        
        layout.addWidget(dim_group)
        
        # Color order
        color_group = QGroupBox("Color Order")
        color_layout = QVBoxLayout(color_group)
        
        self.rgb_order_combo = QComboBox()
        self.rgb_order_combo.addItem("RGB (Red-Green-Blue)", "TFT_RGB")
        self.rgb_order_combo.addItem("BGR (Blue-Green-Red)", "TFT_BGR")
        self.rgb_order_combo.currentIndexChanged.connect(self.configChanged.emit)
        color_layout.addWidget(self.rgb_order_combo)
        
        layout.addWidget(color_group)
        
        # Inversion
        inv_group = QGroupBox("Color Inversion")
        inv_layout = QVBoxLayout(inv_group)
        
        self.inversion_combo = QComboBox()
        self.inversion_combo.addItem("None", "")
        self.inversion_combo.addItem("Inversion ON", "TFT_INVERSION_ON")
        self.inversion_combo.addItem("Inversion OFF", "TFT_INVERSION_OFF")
        self.inversion_combo.currentIndexChanged.connect(self.configChanged.emit)
        inv_layout.addWidget(self.inversion_combo)
        
        layout.addWidget(inv_group)
        
        # Interface mode
        interface_group = QGroupBox("Interface Mode")
        interface_layout = QVBoxLayout(interface_group)
        
        self.interface_combo = QComboBox()
        self.interface_combo.addItem("SPI (Default)", "")
        self.interface_combo.addItem("8-bit Parallel", "TFT_PARALLEL_8_BIT")
        self.interface_combo.addItem("16-bit Parallel (RP2040 only)", "TFT_PARALLEL_16_BIT")
        self.interface_combo.currentIndexChanged.connect(self.configChanged.emit)
        interface_layout.addWidget(self.interface_combo)
        
        self.rpi_display_cb = QCheckBox("RPi Display Type (20MHz max SPI)")
        self.rpi_display_cb.stateChanged.connect(self.configChanged.emit)
        interface_layout.addWidget(self.rpi_display_cb)
        
        self.m5stack_cb = QCheckBox("M5Stack ESP32 Module")
        self.m5stack_cb.stateChanged.connect(self.configChanged.emit)
        interface_layout.addWidget(self.m5stack_cb)
        
        layout.addWidget(interface_group)
        
        # SDA Read option
        sda_group = QGroupBox("SDA Read (ESP32 Only)")
        sda_layout = QVBoxLayout(sda_group)
        
        self.sda_read_cb = QCheckBox("Enable TFT_SDA_READ (for ST7789/GC9A01)")
        self.sda_read_cb.stateChanged.connect(self.configChanged.emit)
        sda_layout.addWidget(self.sda_read_cb)
        
        layout.addWidget(sda_group)
        
        layout.addStretch()
        self.setWidget(content)
    
    def load_config(self, config: ParsedConfig):
        """Load configuration into the tab."""
        # Find active driver
        for driver_id, _ in DRIVERS:
            if driver_id in config.options and config.options[driver_id].enabled:
                st7735_type = None
                if driver_id == "ST7735_DRIVER":
                    for type_id, _ in ST7735_TYPES:
                        if type_id in config.options and config.options[type_id].enabled:
                            st7735_type = type_id
                            break
                self.driver_widget.set_driver(driver_id, st7735_type)
                break
        
        # Display dimensions
        if "TFT_WIDTH" in config.options and config.options["TFT_WIDTH"].enabled:
            self.width_combo.setCurrentText(config.options["TFT_WIDTH"].value or "240")
        if "TFT_HEIGHT" in config.options and config.options["TFT_HEIGHT"].enabled:
            self.height_combo.setCurrentText(config.options["TFT_HEIGHT"].value or "320")
        
        # Color order
        if "TFT_RGB_ORDER" in config.options and config.options["TFT_RGB_ORDER"].enabled:
            order = config.options["TFT_RGB_ORDER"].value
            index = self.rgb_order_combo.findData(order)
            if index >= 0:
                self.rgb_order_combo.setCurrentIndex(index)
        
        # Inversion
        if "TFT_INVERSION_ON" in config.options and config.options["TFT_INVERSION_ON"].enabled:
            self.inversion_combo.setCurrentIndex(1)
        elif "TFT_INVERSION_OFF" in config.options and config.options["TFT_INVERSION_OFF"].enabled:
            self.inversion_combo.setCurrentIndex(2)
        else:
            self.inversion_combo.setCurrentIndex(0)
        
        # Interface mode
        if "TFT_PARALLEL_8_BIT" in config.options and config.options["TFT_PARALLEL_8_BIT"].enabled:
            self.interface_combo.setCurrentIndex(1)
        elif "TFT_PARALLEL_16_BIT" in config.options and config.options["TFT_PARALLEL_16_BIT"].enabled:
            self.interface_combo.setCurrentIndex(2)
        else:
            self.interface_combo.setCurrentIndex(0)
        
        # Other options
        self.rpi_display_cb.setChecked(
            "RPI_DISPLAY_TYPE" in config.options and config.options["RPI_DISPLAY_TYPE"].enabled
        )
        self.m5stack_cb.setChecked(
            "M5STACK" in config.options and config.options["M5STACK"].enabled
        )
        self.sda_read_cb.setChecked(
            "TFT_SDA_READ" in config.options and config.options["TFT_SDA_READ"].enabled
        )
    
    def apply_config(self, config: ParsedConfig):
        """Apply tab settings to the configuration."""
        # Disable all drivers first
        for driver_id, _ in DRIVERS:
            if driver_id in config.options:
                config.options[driver_id].enabled = False
        
        # Enable selected driver
        driver_id, st7735_type = self.driver_widget.get_driver()
        if driver_id and driver_id in config.options:
            config.options[driver_id].enabled = True
        
        # ST7735 type
        for type_id, _ in ST7735_TYPES:
            if type_id in config.options:
                config.options[type_id].enabled = (type_id == st7735_type)
        
        # Display dimensions
        if "TFT_WIDTH" in config.options:
            config.options["TFT_WIDTH"].enabled = True
            config.options["TFT_WIDTH"].value = self.width_combo.currentText()
        if "TFT_HEIGHT" in config.options:
            config.options["TFT_HEIGHT"].enabled = True
            config.options["TFT_HEIGHT"].value = self.height_combo.currentText()
        
        # Color order
        if "TFT_RGB_ORDER" in config.options:
            config.options["TFT_RGB_ORDER"].enabled = True
            config.options["TFT_RGB_ORDER"].value = self.rgb_order_combo.currentData()
        
        # Inversion
        inv_value = self.inversion_combo.currentData()
        if "TFT_INVERSION_ON" in config.options:
            config.options["TFT_INVERSION_ON"].enabled = (inv_value == "TFT_INVERSION_ON")
        if "TFT_INVERSION_OFF" in config.options:
            config.options["TFT_INVERSION_OFF"].enabled = (inv_value == "TFT_INVERSION_OFF")
        
        # Interface mode
        interface_value = self.interface_combo.currentData()
        if "TFT_PARALLEL_8_BIT" in config.options:
            config.options["TFT_PARALLEL_8_BIT"].enabled = (interface_value == "TFT_PARALLEL_8_BIT")
        if "TFT_PARALLEL_16_BIT" in config.options:
            config.options["TFT_PARALLEL_16_BIT"].enabled = (interface_value == "TFT_PARALLEL_16_BIT")
        
        # Other options
        if "RPI_DISPLAY_TYPE" in config.options:
            config.options["RPI_DISPLAY_TYPE"].enabled = self.rpi_display_cb.isChecked()
        if "M5STACK" in config.options:
            config.options["M5STACK"].enabled = self.m5stack_cb.isChecked()
        if "TFT_SDA_READ" in config.options:
            config.options["TFT_SDA_READ"].enabled = self.sda_read_cb.isChecked()

__all__ = [
    "DriverTab",
]
