from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication, QTextEdit, QWidget, 
    QVBoxLayout, QHBoxLayout, QPushButton
)

from styles import CppSyntaxHighlighter, get_theme_manager, ThemeType
# from ...styles import CppSyntaxHighlighter, get_theme_manager, ThemeType

class PreviewTab(QWidget):
    """Tab for previewing the generated configuration file."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        
        # Preview text
        self.preview_text = QTextEdit()
        self.preview_text.setReadOnly(True)
        self.preview_text.setFont(QFont("Monospace", 10))
        
        # Apply syntax highlighting with theme awareness
        self.theme_manager = get_theme_manager()
        theme = "dark" if self.theme_manager.current_theme == ThemeType.DARK else "light"
        self.highlighter = CppSyntaxHighlighter(self.preview_text.document(), theme=theme)
        
        # Connect to theme changes
        self.theme_manager.themeChanged.connect(self._on_theme_changed)
        
        layout.addWidget(self.preview_text)
        
        # Actions
        actions_layout = QHBoxLayout()
        
        refresh_btn = QPushButton("🔄 Refresh Preview")
        refresh_btn.clicked.connect(self.request_refresh)
        actions_layout.addWidget(refresh_btn)
        
        copy_btn = QPushButton("📋 Copy to Clipboard")
        copy_btn.clicked.connect(self.copy_to_clipboard)
        actions_layout.addWidget(copy_btn)
        
        actions_layout.addStretch()
        layout.addLayout(actions_layout)
    
    def _on_theme_changed(self, theme: ThemeType):
        """Update highlighter when theme changes."""
        theme_str = "dark" if theme == ThemeType.DARK else "light"
        self.highlighter.set_theme(theme_str)
    
    def request_refresh(self):
        """Request a refresh from the main window."""
        parent = self.window()
        if hasattr(parent, 'update_preview'):
            parent.update_preview()
    
    def copy_to_clipboard(self):
        """Copy the preview content to clipboard."""
        clipboard = QApplication.clipboard()
        if clipboard:
            clipboard.setText(self.preview_text.toPlainText())
        else:
            print('[ INTERNAL ERROR ]: No clipboard found.')
    
    def set_content(self, content: str):
        """Set the preview content."""
        self.preview_text.setPlainText(content)

__all__ = [
    "PreviewTab",
]
