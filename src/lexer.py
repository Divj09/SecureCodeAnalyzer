"""
Lexical Analyzer for Secure Code Analyzer
Tokenizes C/C++ source code
"""

import re
from enum import Enum
from typing import List, Tuple

class TokenType(Enum):
    """Token types for C/C++ code"""
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    STRING_LITERAL = "STRING_LITERAL"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    PUNCTUATION = "PUNCTUATION"
    FUNCTION_CALL = "FUNCTION_CALL"
    COMMENT = "COMMENT"
    PREPROCESSOR = "PREPROCESSOR"
    UNKNOWN = "UNKNOWN"

class Token:
    """Represents a single token"""
    def __init__(self, type_: TokenType, value: str, line: int, column: int):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column
    
    def __repr__(self):
        return f"Token({self.type.value}, '{self.value}', Line {self.line})"

class Lexer:
    """Lexical analyzer for C/C++ code"""
    
    # C/C++ Keywords
    KEYWORDS = {
        'auto', 'break', 'case', 'char', 'const', 'continue', 'default', 'do',
        'double', 'else', 'enum', 'extern', 'float', 'for', 'goto', 'if',
        'int', 'long', 'register', 'return', 'short', 'signed', 'sizeof', 'static',
        'struct', 'switch', 'typedef', 'union', 'unsigned', 'void', 'volatile', 'while',
        'class', 'public', 'private', 'protected', 'namespace', 'using', 'new', 'delete'
    }
    
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.tokens: List[Token] = []
        self.current_line = 1
        self.current_column = 1
    
    def tokenize(self) -> List[Token]:
        """Main tokenization method"""
        
        patterns = [
            (r'#\s*\w+.*', TokenType.PREPROCESSOR),
            (r'//.*', TokenType.COMMENT),
            (r'/\*[\s\S]*?\*/', TokenType.COMMENT),
            (r'"(?:[^"\\]|\\.)*"', TokenType.STRING_LITERAL),
            (r"'(?:[^'\\]|\\.)*'", TokenType.STRING_LITERAL),
            (r'\b\d+\.?\d*\b', TokenType.NUMBER),
            (r'\b[a-zA-Z_]\w*(?=\s*\()', TokenType.FUNCTION_CALL),
            (r'\b[a-zA-Z_]\w*\b', TokenType.IDENTIFIER),
            (r'[+\-*/%=<>!&|^~]+', TokenType.OPERATOR),
            (r'[(){}\[\];,.]', TokenType.PUNCTUATION),
            (r'\s+', None),
        ]
        
        combined_pattern = '|'.join(f'({pattern})' for pattern, _ in patterns)
        regex = re.compile(combined_pattern)
        
        for match in regex.finditer(self.source_code):
            matched_text = match.group(0)
            
            for i, (pattern, token_type) in enumerate(patterns):
                if match.group(i + 1):
                    if token_type is not None:
                        if token_type == TokenType.IDENTIFIER:
                            if matched_text in self.KEYWORDS:
                                token_type = TokenType.KEYWORD
                        
                        token = Token(
                            token_type,
                            matched_text,
                            self._get_line_number(match.start()),
                            self._get_column_number(match.start())
                        )
                        self.tokens.append(token)
                    break
        
        return self.tokens
    
    def _get_line_number(self, position: int) -> int:
        """Get line number for a given position"""
        return self.source_code[:position].count('\n') + 1
    
    def _get_column_number(self, position: int) -> int:
        """Get column number for a given position"""
        line_start = self.source_code.rfind('\n', 0, position) + 1
        return position - line_start + 1
    
    def get_tokens(self) -> List[Token]:
        """Return tokenized list"""
        return self.tokens