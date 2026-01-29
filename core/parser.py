import re
from .dataclasses import ConfigOption, ParsedConfig
    
# ============================================================================
# Parser
# ============================================================================

class UserSetupParser:
    """Parser for TFT_eSPI User_Setup.h files."""
    
    DEFINE_PATTERN = re.compile(
        r'^(\s*)(//\s*)?#define\s+(\w+)(?:\s+(.+?))?(\s*//.*)?$'
    )
    
    def __init__(self):
        self.config = ParsedConfig()
    
    def parse_file(self, file_path: str) -> ParsedConfig:
        """Parse a User_Setup.h file and extract all configuration options."""
        self.config = ParsedConfig(file_path=file_path)
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.config.raw_lines = f.readlines()
        except Exception as e:
            raise ValueError(f"Failed to read file: {e}")
        
        for line_num, line in enumerate(self.config.raw_lines):
            match = self.DEFINE_PATTERN.match(line)
            if match:
                indent, comment_prefix, name, value, inline_comment = match.groups()
                
                # Clean up value
                if value:
                    value = value.strip()
                    # Remove trailing comments from value
                    if '//' in value:
                        value = value.split('//')[0].strip()
                
                option = ConfigOption(
                    name=name,
                    value=value if value else None,
                    enabled=(comment_prefix is None),
                    line_number=line_num,
                    original_line=line,
                    comment=inline_comment.strip() if inline_comment else ""
                )
                
                self.config.options[name] = option
        
        return self.config
    
    def generate_file_content(self, config: ParsedConfig) -> str:
        """Generate the file content from the configuration."""
        lines = config.raw_lines.copy()
        
        for name, option in config.options.items():
            line_num = option.line_number
            if 0 <= line_num < len(lines):
                lines[line_num] = self._generate_define_line(option)
        
        return ''.join(lines)
    
    def _generate_define_line(self, option: ConfigOption) -> str:
        """Generate a single #define line from an option."""
        prefix = "//" if not option.enabled else ""
        
        if option.value is not None:
            define_part = f"#define {option.name} {option.value}"
        else:
            define_part = f"#define {option.name}"
        
        # Preserve inline comment if present
        if option.comment:
            line = f"{prefix}{define_part}  {option.comment}\n"
        else:
            line = f"{prefix}{define_part}\n"
        
        return line

__all__ = [
    "UserSetupParser"
]
