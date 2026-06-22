import re
from src.lexer import Lexer, TokenType

class CodeConverter:
    def __init__(self, source_code):
        self.source_code = source_code
        self.lexer = Lexer(source_code)

    def convert_to_python(self):
        lines = self.source_code.split('\n')
        python_lines = []
        indent_level = 0
        
        for line in lines:
            line = line.strip()
            
            # 1. Remove Preprocessor
            if not line or line.startswith('#include') or line.startswith('#define'):
                continue
            
            # 2. Handle Closing Braces FIRST (Decrease indent for the current line)
            if '}' in line:
                indent_level = max(0, indent_level - 1)
                if line == '}':
                    continue

            # 3. Transform Function Signatures
            func_match = re.search(r'(void|int|float|char|double)\s+([a-zA-Z_]\w*)\s*\((.*?)\)\s*\{?', line)
            if func_match:
                func_name = func_match.group(2)
                args = func_match.group(3)
                clean_args = re.sub(r'(char\s*\*|int|float|s\s*|float|double)\s*', '', args)
                line = f"def {func_name}({clean_args}):"
            
            # 4. Transform Variable Declarations
            var_match = re.search(r'^(int|char|float|double)\s+([a-zA-Z_]\w*)(\[[^\]]*\])?\s*=?\s*([^;]*);', line)
            if var_match:
                var_name = var_match.group(2)
                var_value = var_match.group(4).strip()
                line = f"{var_name} = {var_value if var_value else 'None'}"

            # 5. Transform Common C Functions
            line = re.sub(r'printf\s*\((.*)\);?', r'print(\1)', line)
            line = re.sub(r'gets\s*\((.*?)\);?', r'\1 = input()', line)
            line = re.sub(r'scanf\s*\(".*?s",\s*(.*?)\);?', r'\1 = input()', line)
            line = re.sub(r'sprintf\s*\((.*?),\s*"(.*?)",\s*(.*?)\);?', r'\1 = f"\2 { \3 }"', line)

            # 6. Cleanup
            if line.endswith(';'):
                line = line[:-1]
            
            # Remove the opening brace from the line text
            if '{' in line:
                line = line.replace('{', '').strip()

            # 7. Append with current indentation
            if line:
                python_lines.append("    " * indent_level + line)

            # 8. Handle Opening Brace LAST (Increase indent for the NEXT lines)
            if '{' in line or (func_match and not line.endswith(':')):
                # If it's a function, we already added ':', but we still need to indent the body
                indent_level += 1
            elif func_match:
                # Function signature always indents the next block
                indent_level += 1

        return "\n".join(python_lines).replace('return 0', 'return').strip()