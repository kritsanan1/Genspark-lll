#!/usr/bin/env python3
"""
Manual extraction of key files from the uploaded listings.
"""

import re
from pathlib import Path

def extract_readme(content, output_path):
    """Extract README.md content."""
    # Look for README.md section
    pattern = r'README\.md\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        readme_content = match.group(1).strip()
        if readme_content and len(readme_content) > 100:  # Reasonable README size
            with open(output_path / 'README.md', 'w', encoding='utf-8') as f:
                f.write(readme_content)
            print(f"Extracted README.md ({len(readme_content)} chars)")
            return True
    return False

def extract_setup_py(content, output_path):
    """Extract setup.py content."""
    # Look for setup.py section
    pattern = r'setup\.py\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        setup_content = match.group(1).strip()
        if setup_content and 'import' in setup_content and 'setup' in setup_content:
            with open(output_path / 'setup.py', 'w', encoding='utf-8') as f:
                f.write(setup_content)
            print(f"Extracted setup.py ({len(setup_content)} chars)")
            return True
    return False

def extract_requirements(content, output_path):
    """Extract requirements.txt content."""
    # Look for requirements.txt section
    pattern = r'requirements\.txt\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        req_content = match.group(1).strip()
        if req_content and ('==' in req_content or '>=' in req_content):
            with open(output_path / 'requirements.txt', 'w', encoding='utf-8') as f:
                f.write(req_content)
            print(f"Extracted requirements.txt ({len(req_content)} chars)")
            return True
    return False

def extract_pyproject(content, output_path):
    """Extract pyproject.toml content."""
    # Look for pyproject.toml section
    pattern = r'pyproject\.toml\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])'
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        proj_content = match.group(1).strip()
        if proj_content and ('[build-system]' in proj_content or '[project]' in proj_content):
            with open(output_path / 'pyproject.toml', 'w', encoding='utf-8') as f:
                f.write(proj_content)
            print(f"Extracted pyproject.toml ({len(proj_content)} chars)")
            return True
    return False

def extract_license(content, output_path):
    """Extract LICENSE content."""
    # Look for LICENSE or LICENSE.txt
    for lic_name in ['LICENSE', 'LICENSE.txt', 'LICENSE.md']:
        pattern = rf'{lic_name}\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])'
        match = re.search(pattern, content, re.DOTALL)
        
        if match:
            lic_content = match.group(1).strip()
            if lic_content and ('MIT' in lic_content or 'Apache' in lic_content or 'GPL' in lic_content):
                with open(output_path / lic_name, 'w', encoding='utf-8') as f:
                    f.write(lic_content)
                print(f"Extracted {lic_name} ({len(lic_content)} chars)")
                return True
    return False

def extract_python_files(content, output_path):
    """Extract key Python files."""
    # Look for Python files with actual content
    py_files = re.findall(r'(\w+\.py)\n(.*?)(?=\n\S+\.\w+\n|\n\n|\n[├└│])', content, re.DOTALL)
    
    extracted = []
    for py_file, py_content in py_files:
        py_content = py_content.strip()
        if py_content and len(py_content) > 50 and ('import ' in py_content or 'def ' in py_content or 'class ' in py_content):
            file_path = output_path / py_file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(py_content)
            extracted.append(py_file)
            print(f"Extracted {py_file} ({len(py_content)} chars)")
    
    return extracted

def extract_from_coqui():
    """Extract from coqui-ai-tts file."""
    with open('/home/user/uploaded_files/coqui-ai-tts-8a5edab282632443.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    output_path = Path('/home/user/webapp/coqui-ai-tts')
    output_path.mkdir(exist_ok=True)
    
    print("Extracting Coqui AI TTS files...")
    extract_readme(content, output_path)
    extract_setup_py(content, output_path)
    extract_requirements(content, output_path)
    extract_pyproject(content, output_path)
    extract_license(content, output_path)
    extract_python_files(content, output_path)
    
    return output_path

def extract_from_pythainlp():
    """Extract from pythainlp file."""
    with open('/home/user/uploaded_files/pythainlp-pythainlp-8a5edab282632443.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    output_path = Path('/home/user/webapp/pythainlp-pythainlp')
    output_path.mkdir(exist_ok=True)
    
    print("Extracting PyThaiNLP files...")
    extract_readme(content, output_path)
    extract_setup_py(content, output_path)
    extract_requirements(content, output_path)
    extract_pyproject(content, output_path)
    extract_license(content, output_path)
    extract_python_files(content, output_path)
    
    return output_path

if __name__ == '__main__':
    print("Starting file extraction...")
    
    coqui_path = extract_from_coqui()
    pythainlp_path = extract_from_pythainlp()
    
    print(f"\nExtraction complete!")
    print(f"Coqui AI TTS files: {coqui_path}")
    print(f"PyThaiNLP files: {pythainlp_path}")
    
    # List extracted files
    print("\nExtracted files:")
    for path in [coqui_path, pythainlp_path]:
        if path.exists():
            print(f"\n{path.name}:")
            for file in path.iterdir():
                if file.is_file():
                    print(f"  - {file.name}")