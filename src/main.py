"""
Main application for Secure Code Analyzer
Command-line interface
"""

import sys
import os
from pathlib import Path
from colorama import init, Fore, Style
from src.analyzer import SecurityAnalyzer

init(autoreset=True)

def print_banner():
    """Print application banner"""
    banner = f"""
{Fore.CYAN}{'='*80}
{Fore.CYAN}            SECURE CODE ANALYZER - SECURITY VULNERABILITY DETECTOR
{Fore.CYAN}{'='*80}
{Fore.YELLOW}            Static Code Analyzer for Security Vulnerabilities
{Fore.GREEN}                      University Project - 2024
{Fore.CYAN}{'='*80}
    """
    print(banner)

def read_file(filepath: str) -> str:
    """Read source code file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"{Fore.RED}Error: File '{filepath}' not found!")
        sys.exit(1)
    except Exception as e:
        print(f"{Fore.RED}Error reading file: {e}")
        sys.exit(1)

def save_report(report: str, output_file: str):
    """Save analysis report to file"""
    try:
        os.makedirs('reports', exist_ok=True)
        output_path = os.path.join('reports', output_file)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"{Fore.GREEN}Report saved to: {output_path}")
    except Exception as e:
        print(f"{Fore.RED}Error saving report: {e}")

def main():
    """Main application entry point"""
    print_banner()
    
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Usage: python -m src.main <source_file>")
        print(f"{Fore.YELLOW}Example: python -m src.main tests/vulnerable_code.c")
        sys.exit(0)
    
    input_file = sys.argv[1]
    
    print(f"{Fore.CYAN}Analyzing file: {Fore.WHITE}{input_file}\n")
    
    source_code = read_file(input_file)
    
    print(f"{Fore.CYAN}Running security analysis...\n")
    
    analyzer = SecurityAnalyzer(source_code)
    vulnerabilities = analyzer.analyze()
    
    report = analyzer.generate_report()
    print(report)
    
    filename = Path(input_file).stem
    save_report(report, f"{filename}_security_report.txt")
    
    if vulnerabilities:
        print(f"\n{Fore.RED}{len(vulnerabilities)} vulnerability(ies) found!")
        print(f"{Fore.YELLOW}Please review the report and fix the issues.")
    else:
        print(f"\n{Fore.GREEN}No vulnerabilities detected! Code looks secure.")

if __name__ == "__main__":
    main()