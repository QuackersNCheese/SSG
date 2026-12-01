from enum import Enum

class TextType(Enum):
    TEXT = ""
    BOLD = "**"
    ITALIC = "_"
    CODE = "'"
    LINK = "["
    FORMAT = "!["