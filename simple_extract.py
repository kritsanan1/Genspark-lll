#!/usr/bin/env python3
"""
Simple script to extract files from directory listing format.
"""

import os
import re
from pathlib import Path

def extract_files(input_file, output_dir):
    """Extract files from directory listing with file contents."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split into lines for processing
    lines = content.split('\n')
    
    # Find where actual file content starts (skip directory structure)
    # Look for patterns that indicate file content vs tree structure
    start_line = 0
    for i, line in enumerate(lines):
        # Skip tree structure lines
        if any(line.startswith(char) for char in ['├', '└', '│']) or line.strip() == '':
            continue
        
        # Look for actual file content indicators
        if any(keyword in line for keyword in ['import ', 'def ', 'class ', '# ', '//', 'MIT License', 'Apache License']):
            start_line = i
            break
        elif i > 1000:  # Safety break
            break
    
    print(f"Starting content extraction from line {start_line}")
    
    # Now extract files based on common patterns
    current_file = None
    current_content = []
    files_extracted = 0
    
    for i in range(start_line, len(lines)):
        line = lines[i]
        original_line = line
        line = line.strip()
        
        # Skip empty lines and tree structure
        if not line or any(line.startswith(char) for char in ['├', '└', '│']):
            continue
        
        # Look for filename indicators (simple heuristic)
        # If a line looks like a filename and the next line looks like content
        if (line.endswith(('.py', '.md', '.txt', '.yml', '.yaml', '.json', '.cfg', '.ini', '.toml')) and 
            i + 1 < len(lines) and lines[i + 1].strip() and 
            not lines[i + 1].startswith(('├', '└', '│'))):
            
            # Save previous file if exists
            if current_file and current_content:
                save_file(output_path, current_file, current_content)
                files_extracted += 1
            
            current_file = line
            current_content = []
            continue
        
        # Add content to current file
        if current_file:
            current_content.append(original_line)
    
    # Save last file
    if current_file and current_content:
        save_file(output_path, current_file, current_content)
        files_extracted += 1
    
    print(f"Extracted {files_extracted} files")

def save_file(output_path, filename, content):
    """Save extracted file content."""
    if not content:
        return
    
    # Create directory if needed
    file_path = output_path / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(content))
    
    print(f"Extracted: {filename}")

def extract_key_files(input_file, output_dir):
    """Extract key files from the listing."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Define key files to look for
    key_files = [
        'README.md', 'setup.py', 'requirements.txt', 'pyproject.toml', 
        'LICENSE', 'LICENSE.txt', 'Makefile', 'setup.cfg'
    ]
    
    # Try to extract these files by looking for their content
    for key_file in key_files:
        # Look for file content after the filename
        pattern = rf'{re.escape(key_file)}\n(.*?)\n(?=\S+\.\w+\n|$)'
        match = re.search(pattern, content, re.DOTALL)
        
        if match:
            file_content = match.group(1).strip()
            if file_content:
                file_path = output_path / key_file
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(file_content)
                print(f"Extracted: {key_file}")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python simple_extract.py <input_file> <output_dir>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = sys.argv[2]
    
    # Try both methods
    extract_key_files(input_file, output_dir)
    extract_files(input_file, output_dir)