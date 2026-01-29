from typing import Dict

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (
    QGroupBox, QLabel, QCheckBox, QScrollArea,
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
)

from core import FONTS, ParsedConfig
# from ...core import FONTS, ParsedConfig

class FontsTab(QScrollArea):
    """Tab for font configuration."""
    
    configChanged = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        
        content = QWidget()
        layout = QVBoxLayout(content)
        
        # Fonts
        fonts_group = QGroupBox("Fonts to Load")
        fonts_layout = QVBoxLayout(fonts_group)
        
        self.font_checkboxes: Dict[str, QCheckBox] = {}
        for font_id, font_desc in FONTS:
            cb = QCheckBox(font_desc)
            cb.stateChanged.connect(self.configChanged.emit)
            self.font_checkboxes[font_id] = cb
            fonts_layout.addWidget(cb)
        
        layout.addWidget(fonts_group)
        
        # Quick actions
        actions_layout = QHBoxLayout()
        
        select_all_btn = QPushButton("Select All")
        select_all_btn.clicked.connect(lambda: self._set_all_fonts(True))
        actions_layout.addWidget(select_all_btn)
        
        select_none_btn = QPushButton("Select None")
        select_none_btn.clicked.connect(lambda: self._set_all_fonts(False))
        actions_layout.addWidget(select_none_btn)
        
        minimal_btn = QPushButton("Minimal (GLCD only)")
        minimal_btn.clicked.connect(self._set_minimal)
        actions_layout.addWidget(minimal_btn)
        
        actions_layout.addStretch()
        layout.addLayout(actions_layout)
        
        # Info
        info_label = QLabel(
            "<i>Note: All fonts together require ~17KB of FLASH. "
            "ESP8266/ESP32 have plenty of memory, so disabling fonts is usually unnecessary.</i>"
        )
        info_label.setWordWrap(True)
        layout.addWidget(info_label)
        
        layout.addStretch()
        self.setWidget(content)
    
    def _set_all_fonts(self, enabled: bool):
        for cb in self.font_checkboxes.values():
            cb.setChecked(enabled)
    
    def _set_minimal(self):
        for font_id, cb in self.font_checkboxes.items():
            cb.setChecked(font_id == "LOAD_GLCD")
    
    def load_config(self, config: ParsedConfig):
        """Load configuration into the tab."""
        for font_id, cb in self.font_checkboxes.items():
            if font_id in config.options:
                cb.setChecked(config.options[font_id].enabled)
            else:
                cb.setChecked(False)
    
    def apply_config(self, config: ParsedConfig):
        """Apply tab settings to the configuration."""
        for font_id, cb in self.font_checkboxes.items():
            if font_id in config.options:
                config.options[font_id].enabled = cb.isChecked()

__all__ = [
    "FontsTab",
]
