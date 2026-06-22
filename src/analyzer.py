"""
Security Analyzer - Detects vulnerabilities in code
"""

import re
from typing import List
from src.lexer import Token, TokenType, Lexer
from src.parser import ASTNode, Parser

class Vulnerability:
    """Represents a security vulnerability"""
    def __init__(self, type_: str, description: str, line: int, severity: str, suggestion: str):
        self.type = type_
        self.description = description
        self.line = line
        self.severity = severity
        self.suggestion = suggestion
    
    def __repr__(self):
        return f"[{self.severity}] Line {self.line}: {self.type} - {self.description}"

class SecurityAnalyzer:
    """Main security analysis engine"""
    
    UNSAFE_FUNCTIONS = {
        'gets': ('Buffer Overflow Risk', 'Use fgets() instead', 'HIGH'),
        'strcpy': ('Buffer Overflow Risk', 'Use strncpy() or strcpy_s()', 'HIGH'),
        'strcat': ('Buffer Overflow Risk', 'Use strncat() or strcat_s()', 'HIGH'),
        'sprintf': ('Buffer Overflow Risk', 'Use snprintf()', 'HIGH'),
        'scanf': ('Buffer Overflow Risk', 'Use fgets() or specify field width', 'MEDIUM'),
        'fscanf': ('Buffer Overflow Risk', 'Specify field width', 'MEDIUM'),
        'sscanf': ('Buffer Overflow Risk', 'Specify field width', 'MEDIUM'),
    }
    
    SUSPICIOUS_PATTERNS = [
        (r'password\s*=\s*["\'].*["\']', 'Hardcoded Password', 'Remove hardcoded credentials', 'HIGH'),
        (r'api[_-]?key\s*=\s*["\'].*["\']', 'Hardcoded API Key', 'Use environment variables', 'HIGH'),
        (r'secret\s*=\s*["\'].*["\']', 'Hardcoded Secret', 'Use secure credential storage', 'HIGH'),
        (r'SELECT.*\+.*FROM', 'Potential SQL Injection', 'Use parameterized queries', 'HIGH'),
    ]
    
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.vulnerabilities: List[Vulnerability] = []
        self.lexer = Lexer(source_code)
        self.tokens = []
        self.ast = None
    
    def analyze(self) -> List[Vulnerability]:
        """Main analysis method"""
        self.tokens = self.lexer.tokenize()
        parser = Parser(self.tokens)
        self.ast = parser.parse()
        
        self._check_unsafe_functions()
        self._check_hardcoded_secrets()
        self._check_sql_injection()
        self._check_buffer_overflow_patterns()
        
        return self.vulnerabilities
    
    def _check_unsafe_functions(self):
        """Detect unsafe function calls"""
        for token in self.tokens:
            if token.type == TokenType.FUNCTION_CALL:
                if token.value in self.UNSAFE_FUNCTIONS:
                    issue, suggestion, severity = self.UNSAFE_FUNCTIONS[token.value]
                    vuln = Vulnerability(
                        type_="Unsafe Function",
                        description=f"Use of unsafe function '{token.value}()': {issue}",
                        line=token.line,
                        severity=severity,
                        suggestion=suggestion
                    )
                    self.vulnerabilities.append(vuln)
    
    def _check_hardcoded_secrets(self):
        """Detect hardcoded passwords, API keys, secrets"""
        lines = self.source_code.split('\n')
        
        for i, line in enumerate(lines, 1):
            if '//' in line or '/*' in line or '*/' in line:
                continue
            
            for pattern, vuln_type, suggestion, severity in self.SUSPICIOUS_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    vuln = Vulnerability(
                        type_=vuln_type,
                        description=f"Detected {vuln_type.lower()} in code",
                        line=i,
                        severity=severity,
                        suggestion=suggestion
                    )
                    self.vulnerabilities.append(vuln)
    
    def _check_sql_injection(self):
        """Detect potential SQL injection vulnerabilities"""
        lines = self.source_code.split('\n')
        sql_keywords = ['SELECT', 'INSERT', 'UPDATE', 'DELETE', 'DROP', 'CREATE']
        
        for i, line in enumerate(lines, 1):
            if any(keyword in line.upper() for keyword in sql_keywords):
                if '+' in line or '<<' in line or 'strcat' in line:
                    vuln = Vulnerability(
                        type_="SQL Injection Risk",
                        description="Potential SQL query concatenation detected",
                        line=i,
                        severity="HIGH",
                        suggestion="Use parameterized queries or prepared statements"
                    )
                    self.vulnerabilities.append(vuln)
    
    def _check_buffer_overflow_patterns(self):
        """Detect buffer overflow patterns"""
        lines = self.source_code.split('\n')
        
        for i, line in enumerate(lines, 1):
            if re.search(r'char\s+\w+\[\d+\]', line):
                context_start = max(0, i - 3)
                context_end = min(len(lines), i + 3)
                context = '\n'.join(lines[context_start:context_end])
                
                if 'gets(' in context or 'strcpy(' in context:
                    vuln = Vulnerability(
                        type_="Buffer Overflow Pattern",
                        description="Fixed-size buffer used with unsafe function",
                        line=i,
                        severity="HIGH",
                        suggestion="Use dynamic memory allocation or safe string functions"
                    )
                    self.vulnerabilities.append(vuln)
    
    def generate_report(self) -> str:
        """Generate formatted security report"""
        if not self.vulnerabilities:
            return "✅ No security vulnerabilities detected!"
        
        report = "\n" + "="*80 + "\n"
        report += "SECURITY ANALYSIS REPORT\n"
        report += "="*80 + "\n\n"
        
        high = [v for v in self.vulnerabilities if v.severity == "HIGH"]
        medium = [v for v in self.vulnerabilities if v.severity == "MEDIUM"]
        low = [v for v in self.vulnerabilities if v.severity == "LOW"]
        
        report += f"Total Vulnerabilities Found: {len(self.vulnerabilities)}\n"
        report += f"  HIGH: {len(high)}\n"
        report += f"  MEDIUM: {len(medium)}\n"
        report += f"  LOW: {len(low)}\n\n"
        report += "-"*80 + "\n\n"
        
        for vuln in sorted(self.vulnerabilities, key=lambda x: (x.severity, x.line)):
            report += f"[{vuln.severity}] Line {vuln.line}: {vuln.type}\n"
            report += f"   Description: {vuln.description}\n"
            report += f"   Suggestion: {vuln.suggestion}\n\n"
        
        report += "="*80 + "\n"
        return report