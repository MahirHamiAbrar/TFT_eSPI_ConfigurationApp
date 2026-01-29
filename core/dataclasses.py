from typing import Dict, List, Optional
from dataclasses import dataclass, field

# ============================================================================
# Data Classes
# ============================================================================

@dataclass
class ConfigOption:
    """Represents a single configuration option from the header file."""
    name: str
    value: Optional[str] = None
    enabled: bool = False
    line_number: int = 0
    original_line: str = ""
    comment: str = ""


@dataclass 
class ParsedConfig:
    """Contains all parsed configuration from a User_Setup.h file."""
    file_path: str = ""
    options: Dict[str, ConfigOption] = field(default_factory=dict)
    raw_lines: List[str] = field(default_factory=list)

__all__ = [
    "ConfigOption",
    "ParsedConfig",
]
