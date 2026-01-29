import re
from PyQt6.QtGui import QFont, QColor, QSyntaxHighlighter, QTextCharFormat

# ============================================================================
# Syntax Highlighter for Preview
# ============================================================================

class CppSyntaxHighlighter(QSyntaxHighlighter):
    """Simple C++ syntax highlighter for the preview. Theme-aware colors."""
    
    # Color schemes for light and dark themes
    COLORS = {
        "dark": {
            "keyword": "#569CD6",
            "number": "#B5CEA8",
            "string": "#CE9178",
            "comment": "#6A9955",
            "macro": "#DCDCAA",
            "preprocessor": "#C586C0",
        },
        "light": {
            "keyword": "#0000FF",
            "number": "#098658",
            "string": "#A31515",
            "comment": "#008000",
            "macro": "#795E26",
            "preprocessor": "#AF00DB",
        }
    }
    
    def __init__(self, parent=None, theme: str = "dark"):
        super().__init__(parent)
        self._theme = theme
        self._setup_rules()
    
    def set_theme(self, theme: str):
        """Update the highlighter theme."""
        self._theme = theme
        self._setup_rules()
        self.rehighlight()
    
    def _setup_rules(self):
        """Setup highlighting rules based on current theme."""
        colors = self.COLORS.get(self._theme, self.COLORS["dark"])
        self.highlighting_rules = []
        
        # Preprocessor directives
        preprocessor_format = QTextCharFormat()
        preprocessor_format.setForeground(QColor(colors["preprocessor"]))
        preprocessor_format.setFontWeight(QFont.Weight.Bold)
        self.highlighting_rules.append(
            (re.compile(r'^#\w+'), preprocessor_format)
        )
        
        # Keywords
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor(colors["keyword"]))
        keyword_format.setFontWeight(QFont.Weight.Bold)
        keywords = ["define", "ifdef", "ifndef", "endif", "include", "if", "else", "elif", "undef"]
        for word in keywords:
            self.highlighting_rules.append(
                (re.compile(rf'#\s*{word}\b'), keyword_format)
            )
        
        # Macro names (after #define)
        macro_format = QTextCharFormat()
        macro_format.setForeground(QColor(colors["macro"]))
        self.highlighting_rules.append(
            (re.compile(r'(?<=#define\s)\w+'), macro_format)
        )
        
        # Numbers
        number_format = QTextCharFormat()
        number_format.setForeground(QColor(colors["number"]))
        self.highlighting_rules.append(
            (re.compile(r'\b\d+\b'), number_format)
        )
        
        # Strings
        string_format = QTextCharFormat()
        string_format.setForeground(QColor(colors["string"]))
        self.highlighting_rules.append(
            (re.compile(r'"[^"]*"'), string_format)
        )
        
        # Comments (must be last to override others)
        self.comment_format = QTextCharFormat()
        self.comment_format.setForeground(QColor(colors["comment"]))
        self.highlighting_rules.append(
            (re.compile(r'//.*'), self.comment_format)
        )
    
    def highlightBlock(self, text):
        for pattern, fmt in self.highlighting_rules:
            for match in pattern.finditer(text):
                self.setFormat(match.start(), match.end() - match.start(), fmt)


__all__ = [
    'CppSyntaxHighlighter'
]
