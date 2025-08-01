#!/usr/bin/env python3
"""
Test script for EPUB to PDF converter

This script demonstrates the functionality of the EPUB to PDF converter
and provides a simple way to test it without having actual EPUB files.
"""

import os
import sys
from pathlib import Path

def test_import():
    """Test if the epub2pdf library can be imported."""
    try:
        from epub_to_pdf import import_epub2pdf
        success = import_epub2pdf()
        if success:
            print("✓ epub2pdf library imported successfully")
            return True
        else:
            print("✗ Failed to import epub2pdf library")
            return False
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_functions():
    """Test if the converter functions are available."""
    try:
        from convert_epub import convert_single_epub, convert_batch_epub
        print("✓ Converter functions imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Failed to import converter functions: {e}")
        return False

def test_epub2pdf_function():
    """Test if the epub2pdf function is callable."""
    try:
        from convert_epub import epub2pdf, import_epub2pdf
        # Make sure the library is imported
        import_epub2pdf()
        if epub2pdf is not None and callable(epub2pdf):
            print("✓ epub2pdf function is callable")
            return True
        else:
            print("✗ epub2pdf function is not callable")
            return False
    except Exception as e:
        print(f"✗ Error testing epub2pdf function: {e}")
        return False

def find_epub_files(directory="."):
    """Find EPUB files in the current directory."""
    epub_files = list(Path(directory).glob("*.epub"))
    return epub_files

def main():
    """Run all tests."""
    print("EPUB to PDF Converter - Test Script")
    print("=" * 40)
    
    # Test 1: Import functionality
    print("\n1. Testing import functionality...")
    import_success = test_import()
    
    # Test 2: Function availability
    print("\n2. Testing function availability...")
    function_success = test_functions()
    
    # Test 3: epub2pdf function
    print("\n3. Testing epub2pdf function...")
    epub2pdf_success = test_epub2pdf_function()
    
    # Test 4: Look for EPUB files
    print("\n4. Looking for EPUB files...")
    epub_files = find_epub_files()
    if epub_files:
        print(f"✓ Found {len(epub_files)} EPUB file(s):")
        for epub_file in epub_files:
            print(f"  - {epub_file}")
    else:
        print("ℹ No EPUB files found in current directory")
        print("  You can test the converter by placing an EPUB file in this directory")
    
    # Summary
    print("\n" + "=" * 40)
    print("Test Summary:")
    print(f"  Import functionality: {'✓' if import_success else '✗'}")
    print(f"  Function availability: {'✓' if function_success else '✗'}")
    print(f"  epub2pdf function: {'✓' if epub2pdf_success else '✗'}")
    print(f"  EPUB files found: {len(epub_files)}")
    
    if import_success and function_success and epub2pdf_success:
        print("\n✓ All tests passed! The converter is ready to use.")
        if epub_files:
            print(f"\nTo test conversion, run:")
            print(f"  python convert_epub.py {epub_files[0]}")
        else:
            print("\nTo test conversion, place an EPUB file in this directory and run:")
            print("  python convert_epub.py your_file.epub")
    else:
        print("\n✗ Some tests failed.")
        
        # Check for Python 3.13+ compatibility issues
        import sys
        if sys.version_info.major == 3 and sys.version_info.minor >= 13:
            print("\n⚠️  Python 3.13+ Compatibility Issue Detected")
            print("The epub2pdf library is not compatible with Python 3.13+")
            print("due to the removal of the 'imghdr' module.")
            print("\nSolutions:")
            print("1. Use Python 3.11 or 3.12:")
            print("   python3.11 -m venv venv")
            print("   source venv/bin/activate")
            print("   pip install git+https://github.com/mashu3/epub2pdf.git")
            print("\n2. Install Python 3.12:")
            print("   brew install python@3.12")
            print("   python3.12 -m venv venv")
            print("   source venv/bin/activate")
            print("   pip install git+https://github.com/mashu3/epub2pdf.git")
        else:
            print("Try running: python convert_epub.py --install")

if __name__ == "__main__":
    main() 