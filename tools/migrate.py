#!/usr/bin/env python3
"""Quick migration script to update HondaECU codebase.

This script performs automated fixes for common Python 2 to 3 issues.
Review all changes before committing!
"""

import os
import re
import sys
from pathlib import Path


def fix_print_statements(content):
    """Convert print statements to print functions."""
    # Simple print statement
    content = re.sub(r'\bprint\s+"([^"]*)"', r'print("\1")', content)
    content = re.sub(r"\bprint\s+'([^']*)'", r"print('\1')", content)
    return content


def fix_string_formatting(content):
    """Update old-style string formatting to f-strings where simple."""
    # % formatting to f-strings (simple cases only)
    patterns = [
        (r'"%s" % \(([^)]+)\)', r'f"{{\1}}"'),
        (r'"([^"]*?)%d([^"]*?)" % \(([^)]+)\)', r'f"\1{{\3:d}}\2"'),
        (r'"([^"]*?)%02x([^"]*?)" % \(([^)]+)\)', r'f"\1{{\3:02x}}\2"'),
    ]
    
    for pattern, replacement in patterns:
        content = re.sub(pattern, replacement, content)
    
    return content


def fix_integer_division(content):
    """Add explicit integer division where needed."""
    # This is conservative - only fixes obvious cases
    # Manual review recommended
    patterns = [
        (r'([a-zA-Z_]\w*)\s*/\s*2\s*\)', r'\1 // 2)'),
        (r'([a-zA-Z_]\w*)\s*/\s*2,', r'\1 // 2,'),
    ]
    
    for pattern, replacement in patterns:
        content = re.sub(pattern, replacement, content)
    
    return content


def fix_wx_changes(content):
    """Fix common wxPython 3.x to 4.x changes."""
    replacements = [
        # Font size needs int cast
        (r'SetPointSize\(([^)]+\.GetPointSize\(\)[^)]+)\)',
         r'SetPointSize(int(\1))'),
        
        # wx.NewId() is deprecated
        (r'wx\.NewId\(\)', r'wx.NewIdRef()'),
    ]
    
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
    
    return content


def add_encoding_declaration(content):
    """Add UTF-8 encoding declaration if missing."""
    if not content.startswith('#') and not content.startswith('"""'):
        return '# -*- coding: utf-8 -*-\n' + content
    return content


def process_file(filepath):
    """Process a single Python file."""
    print(f"Processing {filepath}...")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        # Try with latin-1 if UTF-8 fails
        with open(filepath, 'r', encoding='latin-1') as f:
            content = f.read()
    
    original_content = content
    
    # Apply fixes
    content = add_encoding_declaration(content)
    content = fix_print_statements(content)
    content = fix_string_formatting(content)
    content = fix_integer_division(content)
    content = fix_wx_changes(content)
    
    # Only write if changed
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✓ Updated {filepath}")
        return True
    else:
        print(f"  - No changes needed for {filepath}")
        return False


def main():
    """Main migration function."""
    if len(sys.argv) > 1:
        src_dir = Path(sys.argv[1])
    else:
        src_dir = Path('src')
    
    if not src_dir.exists():
        print(f"Error: Directory {src_dir} not found")
        sys.exit(1)
    
    print(f"Scanning {src_dir} for Python files...")
    
    # Find all Python files
    py_files = list(src_dir.rglob('*.py'))
    
    if not py_files:
        print("No Python files found!")
        sys.exit(1)
    
    print(f"Found {len(py_files)} Python files\n")
    
    # Process each file
    updated_count = 0
    for py_file in py_files:
        if process_file(py_file):
            updated_count += 1
    
    print(f"\n{'='*60}")
    print(f"Migration complete!")
    print(f"Updated: {updated_count}/{len(py_files)} files")
    print(f"{'='*60}")
    print("\nNext steps:")
    print("1. Review all changes with: git diff")
    print("2. Test the application: python src/__main__.py")
    print("3. Run code quality checks: black src/ && flake8 src/")
    print("4. Commit changes if everything works")


if __name__ == '__main__':
    main()
