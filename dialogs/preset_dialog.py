from pathlib import Path
from typing import Optional

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QPushButton, 
    QMessageBox, QDialog, QListWidget, QListWidgetItem
)

from core.constants import *
# from ..core.constants import *

# ============================================================================
# Preset Dialog
# ============================================================================

class PresetDialog(QDialog):
    """Dialog for managing configuration presets."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Configuration Presets")
        self.setMinimumSize(500, 400)
        
        self.presets_dir = Path.home() / ".tft_espi_config" / "presets"
        self.presets_dir.mkdir(parents=True, exist_ok=True)
        
        layout = QVBoxLayout(self)
        
        # Preset list
        self.preset_list = QListWidget()
        self.refresh_presets()
        layout.addWidget(self.preset_list)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        self.load_btn = QPushButton("Load")
        self.load_btn.clicked.connect(self.accept)
        btn_layout.addWidget(self.load_btn)
        
        self.delete_btn = QPushButton("Delete")
        self.delete_btn.clicked.connect(self.delete_preset)
        btn_layout.addWidget(self.delete_btn)
        
        btn_layout.addStretch()
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addLayout(btn_layout)
    
    def refresh_presets(self):
        """Refresh the list of available presets."""
        self.preset_list.clear()
        for preset_file in self.presets_dir.glob("*.json"):
            item = QListWidgetItem(preset_file.stem)
            item.setData(Qt.ItemDataRole.UserRole, str(preset_file))
            self.preset_list.addItem(item)
    
    def delete_preset(self):
        """Delete the selected preset."""
        item = self.preset_list.currentItem()
        if item:
            preset_path = item.data(Qt.ItemDataRole.UserRole)
            reply = QMessageBox.question(
                self, "Delete Preset",
                f"Are you sure you want to delete '{item.text()}'?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                Path(preset_path).unlink()
                self.refresh_presets()
    
    def get_selected_preset(self) -> Optional[str]:
        """Get the path of the selected preset."""
        item = self.preset_list.currentItem()
        return item.data(Qt.ItemDataRole.UserRole) if item else None


# ============================================================================
# Main Window Tabs
# ============================================================================