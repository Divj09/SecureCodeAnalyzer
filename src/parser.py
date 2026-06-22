"""
Parser for Secure Code Analyzer
Builds a simplified AST (Abstract Syntax Tree)
"""

from typing import List, Optional
from src.lexer import Token, TokenType

class ASTNode:
    """Base class for AST nodes"""
    def __init__(self, node_type: str, value: str = "", line: int = 0):
        self.node_type = node_type
        self.value = value
        self.line = line
        self.children: List[ASTNode] = []
    
    def add_child(self, child: 'ASTNode'):
        self.children.append(child)
    
    def __repr__(self, level=0):
        ret = "  " * level + f"{self.node_type}: {self.value} (Line {self.line})\n"
        for child in self.children:
            ret += child.__repr__(level + 1)
        return ret

class Parser:
    """Simple parser for C/C++ code"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0
        self.ast = ASTNode("Program", "Root")
    
    def parse(self) -> ASTNode:
        """Parse tokens and build AST"""
        while self.current < len(self.tokens):
            self._parse_statement()
        return self.ast
    
    def _current_token(self) -> Optional[Token]:
        """Get current token"""
        if self.current < len(self.tokens):
            return self.tokens[self.current]
        return None
    
    def _advance(self):
        """Move to next token"""
        self.current += 1
    
    def _parse_statement(self):
        """Parse a single statement"""
        token = self._current_token()
        
        if token is None:
            return
        
        if token.type == TokenType.FUNCTION_CALL:
            func_node = ASTNode("FunctionCall", token.value, token.line)
            self.ast.add_child(func_node)
            self._advance()
            
            if self._current_token() and self._current_token().value == '(':
                self._advance()
                self._parse_arguments(func_node)
        
        elif token.type == TokenType.STRING_LITERAL:
            string_node = ASTNode("StringLiteral", token.value, token.line)
            self.ast.add_child(string_node)
            self._advance()
        
        elif token.type == TokenType.KEYWORD and token.value in ['int', 'char', 'float', 'double', 'void']:
            var_node = ASTNode("VariableDeclaration", token.value, token.line)
            self.ast.add_child(var_node)
            self._advance()
        
        elif token.type == TokenType.IDENTIFIER:
            if any(sql_keyword in token.value.upper() for sql_keyword in ['SELECT', 'INSERT', 'UPDATE', 'DELETE', 'QUERY']):
                sql_node = ASTNode("SQLRelated", token.value, token.line)
                self.ast.add_child(sql_node)
            self._advance()
        
        else:
            self._advance()
    
    def _parse_arguments(self, parent_node: ASTNode):
        """Parse function arguments"""
        while self._current_token() and self._current_token().value != ')':
            token = self._current_token()
            arg_node = ASTNode("Argument", token.value, token.line)
            parent_node.add_child(arg_node)
            self._advance()
        
        if self._current_token() and self._current_token().value == ')':
            self._advance()