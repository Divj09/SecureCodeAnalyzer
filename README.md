# 🛡️ DEUX - Ultimate Code Security Suite

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge&logo=flask)
![HTML5](https://img.shields.io/badge/HTML5-CSS3-orange?style=for-the-badge&logo=html5)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow?style=for-the-badge&logo=javascript)

**SecureCodeAnalyzer** is a powerful Static Code Analysis tool designed to detect security vulnerabilities in C/C++ source code. Unlike dynamic analysis, DEUX analyzes code without executing it, utilizing core **Compiler Design** principles to identify risks such as buffer overflows, SQL injections, and hardcoded credentials.

---

## 🚀 Key Features

The suite provides a comprehensive set of tools for developers and security researchers:

### 1. 🛡️ Security Analyzer
Scans code for critical vulnerabilities:
- **Buffer Overflow:** Detects unsafe functions like `gets()`, `strcpy()`, and `sprintf()`.
- **Hardcoded Secrets:** Identifies passwords and API keys embedded in the source.
- **SQL Injection:** Flags dangerous string concatenations in database queries.
- **Input Validation:** Detects unsafe `scanf()` usage.

### 2. 🧩 Lexical Analyzer (Tokenizer)
Implements the first phase of a compiler. It breaks the source code into a stream of **Tokens** (Keywords, Identifiers, Operators, Literals), providing a visual breakdown of how the compiler "sees" the code.

### 3. 🔄 Code Converter (C $\rightarrow$ Python)
A structural transpiler that converts C code into Python. It handles:
- Function signature transformation (`void` $\rightarrow$ `def`).
- Indentation mapping (Converting C curly braces `{}` into Python's whitespace-based blocks).
- Syntax mapping (e.g., `printf` $\rightarrow$ `print`).

### 4. 📐 Code Metrics
Calculates software quality metrics:
- **Lines of Code (LOC):** Total, code, comment, and blank lines.
- **Token Count:** Total number of lexemes.
- **Complexity:** Counts function calls to estimate program size.

### 5. 🪄 Code Formatter
A beautifier that automatically corrects indentation and aligns braces to make legacy C code readable.

### 6. 📄 Report Generator
Generates a professional, timestamped `.txt` security report that can be downloaded for auditing purposes.

---

## 🎓 Compiler Design Implementation

This project serves as a practical implementation of the **Front-End of a Compiler**:

| Phase | Implementation | Technical Detail |
| :--- | :--- | :--- |
| **Lexical Analysis** | `lexer.py` | Uses Regular Expressions (Finite Automata) to categorize text into Tokens. |
| **Syntax Analysis** | `parser.py` | Implements Recursive Descent Parsing to build an **Abstract Syntax Tree (AST)**. |
| **Semantic Analysis** | `analyzer.py` | Analyzes the AST and Token stream to find security flaws (Context-sensitive analysis). |
| **Code Generation** | `converter.py` | Performs structural translation from one language grammar to another. |

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps
1. **Clone the repository:**
   ```bash
   git clone https://github.com/YourUsername/SecureCodeAnalyzer.git
   cd SecureCodeAnalyzer
Create a Virtual Environment:

Bash

python -m venv venv
Activate the Environment:

Windows: venv\Scripts\activate
Linux/Mac: source venv/bin/activate
Install Dependencies:

Bash

pip install -r requirements.txt
Run the Application:

Bash

python web/app.py
Access the Tool: Open your browser and go to http://localhost:5000

📁 Project Structure
text

SecureCodeAnalyzer/
├── src/                # Core Logic (Compiler Phases)
│   ├── lexer.py        # Tokenization engine
│   ├── parser.py       # AST construction
│   ├── analyzer.py     # Security rule engine
│   └── converter.py    # C to Python translation
├── web/                # Web Interface
│   ├── app.py          # Flask API Server
│   └── templates/
│       └── index.html  # Modern Glassmorphism UI
├── tests/              # Test cases (Secure vs Vulnerable)
├── reports/            # Generated security reports
└── requirements.txt    # Project dependencies


🌟 UI/UX Highlights
Glassmorphism Design: A futuristic, dark-themed interface with blur effects.
Real-time Feedback: Asynchronous API calls for a seamless, no-reload experience.
Professional Editor: Integrated CodeMirror for syntax highlighting and line numbering.
Cyberpunk Animations: Animated grid backgrounds and floating particles for a high-tech feel.
