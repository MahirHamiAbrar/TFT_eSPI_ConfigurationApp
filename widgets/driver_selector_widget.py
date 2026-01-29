from typing import Optional, Tuple
from core import DRIVERS, ST7735_TYPES
# from ..core import DRIVERS, ST7735_TYPES

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox, QLabel, QComboBox
)


class DriverSelectorWidget(QWidget):
    """Widget for selecting the display driver."""
    
    driverChanged = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        
        # Driver selection
        driver_layout = QHBoxLayout()
        driver_layout.addWidget(QLabel("Display Driver:"))
        
        self.driver_combo = QComboBox()
        self.driver_combo.addItem("-- Select Driver --", "")
        for driver_id, driver_name in DRIVERS:
            self.driver_combo.addItem(driver_name, driver_id)
        
        self.driver_combo.currentIndexChanged.connect(self._on_driver_changed)
        driver_layout.addWidget(self.driver_combo, 1)
        
        layout.addLayout(driver_layout)
        
        # ST7735 specific options
        self.st7735_group = QGroupBox("ST7735 Display Type")
        self.st7735_group.setVisible(False)
        st7735_layout = QVBoxLayout(self.st7735_group)
        
        self.st7735_combo = QComboBox()
        self.st7735_combo.addItem("-- Select Type --", "")
        for type_id, type_name in ST7735_TYPES:
            self.st7735_combo.addItem(type_name, type_id)
        st7735_layout.addWidget(self.st7735_combo)
        
        layout.addWidget(self.st7735_group)
    
    def _on_driver_changed(self, index):
        driver_id = self.driver_combo.currentData()
        self.st7735_group.setVisible(driver_id == "ST7735_DRIVER")
        self.driverChanged.emit(driver_id)
    
    def set_driver(self, driver_id: str, st7735_type: Optional[str] = None):
        """Set the current driver."""
        index = self.driver_combo.findData(driver_id)
        if index >= 0:
            self.driver_combo.setCurrentIndex(index)
        
        if st7735_type:
            index = self.st7735_combo.findData(st7735_type)
            if index >= 0:
                self.st7735_combo.setCurrentIndex(index)
    
    def get_driver(self) -> Tuple[str, Optional[str]]:
        """Get the selected driver and ST7735 type if applicable."""
        driver_id = self.driver_combo.currentData()
        st7735_type = None
        if driver_id == "ST7735_DRIVER":
            st7735_type = self.st7735_combo.currentData()
        return driver_id, st7735_type

__all__ = [
    "DriverSelectorWidget"
]
