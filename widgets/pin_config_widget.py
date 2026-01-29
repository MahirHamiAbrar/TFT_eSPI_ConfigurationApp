from typing import Optional, Tuple
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QLabel, QLineEdit, QCheckBox
)

from core.parser import ConfigOption
# from ..core.parser import ConfigOption

class PinConfigWidget(QWidget):
    """Widget for configuring a single pin."""
    
    valueChanged = pyqtSignal()
    
    def __init__(self, pin_name: str, description: str, parent=None):
        super().__init__(parent)
        self.pin_name = pin_name
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 2, 0, 2)
        
        self.enable_checkbox = QCheckBox()
        self.enable_checkbox.setToolTip(f"Enable/Disable {pin_name}")
        layout.addWidget(self.enable_checkbox)
        
        self.label = QLabel(f"{pin_name}:")
        self.label.setMinimumWidth(100)
        self.label.setToolTip(description)
        layout.addWidget(self.label)
        
        self.value_edit = QLineEdit()
        self.value_edit.setPlaceholderText("Pin number or -1")
        self.value_edit.setMaximumWidth(100)
        layout.addWidget(self.value_edit)
        
        self.desc_label = QLabel(description)
        self.desc_label.setStyleSheet("color: gray;")
        layout.addWidget(self.desc_label)
        
        layout.addStretch()
        
        # Connect signals
        self.enable_checkbox.stateChanged.connect(self._on_state_changed)
        self.value_edit.textChanged.connect(self.valueChanged.emit)
    
    def _on_state_changed(self, state):
        self.value_edit.setEnabled(state == Qt.CheckState.Checked.value)
        self.valueChanged.emit()
    
    def set_config(self, option: Optional[ConfigOption]):
        """Set the widget state from a ConfigOption."""
        if option:
            self.enable_checkbox.setChecked(option.enabled)
            self.value_edit.setText(option.value or "")
            self.value_edit.setEnabled(option.enabled)
        else:
            self.enable_checkbox.setChecked(False)
            self.value_edit.setText("")
            self.value_edit.setEnabled(False)
    
    def get_config(self) -> Tuple[bool, Optional[str]]:
        """Get the current configuration."""
        enabled = self.enable_checkbox.isChecked()
        value = self.value_edit.text().strip() if enabled else None
        return enabled, value

__all__ = [
    'PinConfigWidget'
]