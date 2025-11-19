#!/usr/bin/env python3
"""
Extract actual file contents from directory structure listings.
This script parses files that contain directory structures followed by file contents.
"""

import os
import re
import sys
from pathlib import Path

def extract_files_from_listing(input_file, output_dir):
    """
    Extract files from a directory listing that contains both structure and file contents.
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    current_file = None
    current_content = []
    file_count = 0
    
    # Look for patterns that indicate file content vs directory structure
    in_file_content = False
    
    for i, line in enumerate(lines):
        line = line.rstrip()
        
        # Skip directory structure lines (lines that start with tree-like characters)
        if re.match(r'^[├└│\s]*[├└]──', line) or line.strip() == 'Directory structure:':
            continue
            
        # Look for actual file content (non-directory, non-tree lines)
        if line.strip() and not re.match(r'^[├└│\s]*[├└]──', line):
            # This looks like file content
            if current_file is None:
                # Try to determine if this is the start of a file
                # Look ahead to see if this might be a filename
                if i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r'^[├└│\s]*[├└]──', lines[i + 1].strip()):
                    # This appears to be file content, but we don't know the filename
                    # Try to infer from context or create a numbered file
                    current_file = f"extracted_file_{file_count}.txt"
                    file_count += 1
            
            if current_file:
                current_content.append(line)
        else:
            # End of current file content
            if current_file and current_content:
                # Save the file
                file_path = output_path / current_file
                file_path.parent.mkdir(parents=True, exist_ok=True)
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(current_content))
                
                print(f"Extracted: {current_file}")
                current_file = None
                current_content = []
    
    # Save the last file if exists
    if current_file and current_content:
        file_path = output_path / current_file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(current_content))
        
        print(f"Extracted: {current_file}")

def parse_coqui_tts_file(input_file, output_dir):
    """
    Parse the specific format of the coqui-ai-tts file.
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by directory structure and file content
    lines = content.split('\n')
    
    # Skip the directory structure part (first few hundred lines)
    # Look for where actual file content starts
    start_idx = 0
    for i, line in enumerate(lines):
        if line.strip() and not line.startswith('    ') and not line.startswith('│') and not line.startswith('├') and not line.startswith('└'):
            if 'MIT License' in line or 'import ' in line or 'def ' in line or 'class ' in line:
                start_idx = i
                break
    
    if start_idx == 0:
        start_idx = 500  # Default skip first 500 lines
    
    current_file = None
    current_content = []
    file_count = 0
    
    # Try to extract key files first
    key_files = {
        'README.md': False,
        'setup.py': False,
        'requirements.txt': False,
        'pyproject.toml': False,
        'LICENSE': False,
        'LICENSE.txt': False,
    }
    
    for i in range(start_idx, len(lines)):
        line = lines[i]
        
        # Look for filename indicators
        if line.strip().endswith('.py') and i + 1 < len(lines) and lines[i + 1].strip():
            # Potential Python file
            if 'import ' in lines[i + 1] or 'def ' in lines[i + 1] or 'class ' in lines[i + 1]:
                if current_file:
                    save_file(output_path, current_file, current_content)
                current_file = line.strip()
                current_content = []
                continue
        elif line.strip().endswith('.md') and i + 1 < len(lines):
            # Potential markdown file
            if lines[i + 1].strip().startswith('#'):
                if current_file:
                    save_file(output_path, current_file, current_content)
                current_file = line.strip()
                current_content = []
                continue
        elif line.strip().endswith('.txt') and i + 1 < len(lines):
            # Potential text file
            if current_file:
                save_file(output_path, current_file, current_content)
            current_file = line.strip()
            current_content = []
            continue
        
        if current_file:
            current_content.append(line)
    
    # Save last file
    if current_file:
        save_file(output_path, current_file, current_content)

def save_file(output_path, filename, content):
    """Save extracted file content."""
    if not content:
        return
    
    file_path = output_path / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(content))
    
    print(f"Extracted: {filename}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python extract_files.py <input_file> <output_dir>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = sys.argv[2]
    
    if 'coqui-ai-tts' in input_file:
        parse_coqui_tts_file(input_file, output_dir)
    else:
        extract_files_from_listing(input_file, output_dir)

if __name__ == '__main__':
    main()