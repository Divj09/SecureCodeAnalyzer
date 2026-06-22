"""
================================================================================
PROJECT: SECURE CODE ANALYZER - ULTIMATE EDITION
FILE: web/app.py
DESCRIPTION: Flask Backend Server acting as the Bridge between the 
             Frontend (UI) and the Backend Logic (Compiler Components).
================================================================================
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import sys
import os
from datetime import datetime

# ==============================================================================
# SYSTEM PATH CONFIGURATION
# Ensures the 'src' folder is recognized as a package.
# ==============================================================================
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.analyzer import SecurityAnalyzer
from src.lexer import Lexer
from src.converter import CodeConverter

app = Flask(__name__)
CORS(app)

# Directory to store generated security reports
REPORT_FOLDER = 'reports'
os.makedirs(REPORT_FOLDER, exist_ok=True)

# ------------------------------------------------------------------------------
# ROUTE: Homepage
# ------------------------------------------------------------------------------
@app.route('/')
def index():
    """Serves the main HTML interface (index.html)"""
    return render_template('index.html')

# ------------------------------------------------------------------------------
# ROUTE: Security Analysis
# ------------------------------------------------------------------------------
@app.route('/analyze', methods=['POST'])
def analyze_code():
    try:
        data = request.get_json()
        source_code = data.get('code', '')
        
        if not source_code.strip():
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        analyzer = SecurityAnalyzer(source_code)
        vulnerabilities = analyzer.analyze()
        
        vulns_list = [{
            'type': v.type,
            'description': v.description,
            'line': v.line,
            'severity': v.severity,
            'suggestion': v.suggestion
        } for v in vulnerabilities]
        
        stats = {
            'total': len(vulnerabilities),
            'high': len([v for v in vulnerabilities if v.severity == 'HIGH']),
            'medium': len([v for v in vulnerabilities if v.severity == 'MEDIUM']),
            'low': len([v for v in vulnerabilities if v.severity == 'LOW'])
        }
        
        return jsonify({
            'success': True,
            'vulnerabilities': vulns_list,
            'statistics': stats,
            'report': analyzer.generate_report()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ------------------------------------------------------------------------------
# ROUTE: Lexical Analysis (Tokenizer)
# ------------------------------------------------------------------------------
@app.route('/tokenize', methods=['POST'])
def tokenize_code():
    try:
        data = request.get_json()
        source_code = data.get('code', '')
        
        if not source_code.strip():
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        
        tokens_list = [{
            'type': token.type.value,
            'value': token.value,
            'line': token.line,
            'column': token.column
        } for token in tokens]
        
        return jsonify({
            'success': True,
            'tokens': tokens_list,
            'total': len(tokens_list)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ------------------------------------------------------------------------------
# ROUTE: Code Formatter
# ------------------------------------------------------------------------------
@app.route('/format', methods=['POST'])
def format_code():
    try:
        data = request.get_json()
        source_code = data.get('code', '')
        
        lines = source_code.split('\n')
        formatted_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            if not stripped:
                formatted_lines.append("")
                continue
                
            if stripped.startswith('}'):
                indent_level = max(0, indent_level - 1)
            
            formatted_lines.append('    ' * indent_level + stripped)
            
            if stripped.endswith('{'):
                indent_level += 1
        
        formatted_code = '\n'.join(formatted_lines)
        
        return jsonify({
            'success': True,
            'formatted_code': formatted_code
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ------------------------------------------------------------------------------
# ROUTE: Code Converter (C -> Python)
# ------------------------------------------------------------------------------
@app.route('/convert', methods=['POST'])
def convert_code():
    try:
        data = request.get_json()
        source_code = data.get('code', '')
        target_lang = data.get('target_lang', 'python')

        if not source_code.strip():
            return jsonify({'success': False, 'error': 'No code provided'}), 400

        converter = CodeConverter(source_code)
        
        if target_lang == 'python':
            converted_code = converter.convert_to_python()
        else:
            return jsonify({'success': False, 'error': f'Language {target_lang} not supported yet'}), 400

        return jsonify({
            'success': True,
            'converted_code': converted_code
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ------------------------------------------------------------------------------
# ROUTE: Code Metrics
# ------------------------------------------------------------------------------
@app.route('/metrics', methods=['POST'])
def code_metrics():
    try:
        data = request.get_json()
        source_code = data.get('code', '')
        
        lines = source_code.split('\n')
        total_lines = len(lines)
        code_lines = len([l for l in lines if l.strip() and not l.strip().startswith('//')])
        comment_lines = len([l for l in lines if l.strip().startswith('//')])
        blank_lines = len([l for l in lines if not l.strip()])
        
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        functions = len([t for t in tokens if t.type.value == 'FUNCTION_CALL'])
        
        return jsonify({
            'success': True,
            'metrics': {
                'total_lines': total_lines,
                'code_lines': code_lines,
                'comment_lines': comment_lines,
                'blank_lines': blank_lines,
                'total_tokens': len(tokens),
                'function_calls': functions
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ------------------------------------------------------------------------------
# ROUTE: Examples
# ------------------------------------------------------------------------------
@app.route('/examples')
def get_examples():
    examples = {
        'vulnerable': '''#include <stdio.h>
#include <string.h>

#define DB_PASSWORD "admin123"

void unsafe_input() {
    char buffer[50];
    printf("Enter name: ");
    gets(buffer);
    printf("Hello %s\\n", buffer);
}

void build_query(char *username) {
    char query[200];
    sprintf(query, "SELECT * FROM users WHERE username = '" + username + "'");
}

int main() {
    char password[] = "secret123";
    char user_input[100];
    
    scanf("%s", user_input);
    unsafe_input();
    
    return 0;
}''',
        'secure': '''#include <stdio.h>
#include <string.h>

#define MAX_INPUT 100

void secure_input() {
    char buffer[MAX_INPUT];
    printf("Enter your name: ");
    
    if (fgets(buffer, sizeof(buffer), stdin) != NULL) {
        buffer[strcspn(buffer, "\\n")] = 0;
        printf("Hello, %s\\n", buffer);
    }
}

int main() {
    char user_input[MAX_INPUT];
    
    printf("Enter username: ");
    fgets(user_input, sizeof(user_input), stdin);
    
    secure_input();
    
    return 0;
}'''
    }
    return jsonify(examples)

# ------------------------------------------------------------------------------
# ROUTE: Download Report
# ------------------------------------------------------------------------------
@app.route('/download-report', methods=['POST'])
def download_report():
    try:
        data = request.get_json()
        report_content = data.get('report', '')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'security_report_{timestamp}.txt'
        filepath = os.path.join(REPORT_FOLDER, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        return send_file(filepath, as_attachment=True, download_name=filename)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==============================================================================
# MAIN ENTRY POINT
# ==============================================================================
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 SECURE CODE ANALYZER - ULTIMATE EDITION")
    print("="*60)
    print("📍 Open your browser at: http://localhost:5000")
    print("="*60 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)