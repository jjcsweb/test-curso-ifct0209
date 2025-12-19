#!/usr/bin/env python3
"""
Script to extract text from DOCX files in the knowledge base
"""
import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_text_from_docx(docx_path):
    """Extract text from a DOCX file"""
    try:
        with zipfile.ZipFile(docx_path, 'r') as zip_ref:
            xml_content = zip_ref.read('word/document.xml')
            
        # Parse XML
        root = ET.fromstring(xml_content)
        
        # Extract text from all text elements
        namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        text_elements = root.findall('.//w:t', namespace)
        
        text = '\n'.join([elem.text for elem in text_elements if elem.text])
        return text
    except Exception as e:
        return f"Error extracting {docx_path}: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_docx.py <path_to_docx>")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    if not os.path.exists(docx_path):
        print(f"File not found: {docx_path}")
        sys.exit(1)
    
    text = extract_text_from_docx(docx_path)
    print(text)
