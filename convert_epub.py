#!/usr/bin/env python3
"""
EPUB to PDF Converter Script

This script converts EPUB files to PDF format using the epub2pdf library.
It supports both single file conversion and batch processing of multiple files.

Usage:
    python epub_to_pdf.py <epub_file> [output_pdf]
    python epub_to_pdf.py --batch <directory>
    python epub_to_pdf.py --help

Requirements:
    pip install git+https://github.com/mashu3/epub2pdf.git
"""

import os
import sys
import argparse
import glob
from pathlib import Path
from typing import List, Optional

# Global variable to store the epub2pdf function
epub2pdf = None

def import_epub2pdf():
    """Import the epub2pdf function."""
    global epub2pdf
    try:
        from epub2pdf import EpubPdfConverter
        epub2pdf = EpubPdfConverter
        return True
    except ImportError as e:
        print(f"Import error: {e}")
        return False
    except ModuleNotFoundError as e:
        if "imghdr" in str(e):
            print("Error: The epub2pdf library is not compatible with Python 3.13+")
            print("The 'imghdr' module was removed in Python 3.13.")
            print("Please use Python 3.11 or 3.12 for better compatibility.")
        else:
            print(f"Module not found: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error importing epub2pdf: {e}")
        return False


def install_epub2pdf():
    """Install the epub2pdf library if not already installed."""
    try:
        import subprocess
        import sys
        import os
        
        print("Installing epub2pdf library...")
        
        # Check Python version compatibility
        python_version = sys.version_info
        if python_version.major == 3 and python_version.minor >= 13:
            print("Warning: Python 3.13+ detected.")
            print("The epub2pdf library may have compatibility issues with Python 3.13+")
            print("due to the removal of the 'imghdr' module.")
            print("Consider using Python 3.11 or 3.12 for better compatibility.")
            print()
        
        # Check if we're in a virtual environment
        in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
        
        if not in_venv:
            print("Warning: Not running in a virtual environment.")
            print("It's recommended to use a virtual environment to avoid conflicts.")
            print("You can create one with: python3 -m venv venv")
            print("Then activate it with: source venv/bin/activate")
            print()
            print("Attempting to install anyway...")
        
        # Try to install the library
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                "git+https://github.com/mashu3/epub2pdf.git"
            ])
            print("epub2pdf library installed successfully!")
        except subprocess.CalledProcessError as e:
            if "externally-managed-environment" in str(e):
                print("Error: This Python environment is externally managed.")
                print("Please use one of the following solutions:")
                print()
                print("1. Use a virtual environment:")
                print("   python3 -m venv venv")
                print("   source venv/bin/activate")
                print("   pip install git+https://github.com/mashu3/epub2pdf.git")
                print()
                print("2. Use pipx (recommended for applications):")
                print("   brew install pipx")
                print("   pipx install git+https://github.com/mashu3/epub2pdf.git")
                print()
                print("3. Force install (not recommended):")
                print("   pip install --user git+https://github.com/mashu3/epub2pdf.git")
                sys.exit(1)
            else:
                raise e
        
        # Try to import after installation
        if not import_epub2pdf():
            print("Warning: Library installed but import failed.")
            if python_version.major == 3 and python_version.minor >= 13:
                print("This is likely due to Python 3.13+ compatibility issues.")
                print("Consider using Python 3.11 or 3.12.")
        
    except subprocess.CalledProcessError as e:
        print(f"Error installing epub2pdf: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error during installation: {e}")
        sys.exit(1)


def convert_single_epub(epub_path: str, output_path: Optional[str] = None) -> bool:
    """
    Convert a single EPUB file to PDF.
    
    Args:
        epub_path: Path to the input EPUB file
        output_path: Path for the output PDF file (optional)
        
    Returns:
        bool: True if conversion successful, False otherwise
    """
    try:
        epub_file = Path(epub_path)
        
        if not epub_file.exists():
            print(f"Error: EPUB file not found: {epub_path}")
            return False
            
        if not epub_file.suffix.lower() == '.epub':
            print(f"Error: File is not an EPUB: {epub_path}")
            return False
        
        # Generate output path if not provided
        if output_path is None:
            output_path = epub_file.with_suffix('.pdf')
        else:
            output_path = Path(output_path)
        
        print(f"Converting: {epub_file.name}")
        print(f"Output: {output_path}")
        
        # Convert EPUB to PDF
        if epub2pdf is None:
            raise ImportError("epub2pdf class not available")
        
        # Create converter instance with default settings
        converter = epub2pdf(
            input_path=str(epub_file),
            output_path=str(output_path),
            pagelayout='TwoPageRight',  # Default layout
            pagemode='UseNone',         # Default mode
            direction='R2L'             # Default direction
        )
        converter.convert()
        
        if output_path.exists():
            print(f"✓ Successfully converted: {epub_file.name} -> {output_path.name}")
            return True
        else:
            print(f"✗ Conversion failed: {epub_file.name}")
            return False
            
    except Exception as e:
        print(f"✗ Error converting {epub_path}: {e}")
        return False


def convert_batch_epub(directory: str, recursive: bool = False) -> None:
    """
    Convert all EPUB files in a directory to PDF.
    
    Args:
        directory: Directory containing EPUB files
        recursive: Whether to search subdirectories recursively
    """
    try:
        dir_path = Path(directory)
        
        if not dir_path.exists():
            print(f"Error: Directory not found: {directory}")
            return
            
        if not dir_path.is_dir():
            print(f"Error: Path is not a directory: {directory}")
            return
        
        # Find all EPUB files
        if recursive:
            pattern = "**/*.epub"
        else:
            pattern = "*.epub"
            
        epub_files = list(dir_path.glob(pattern))
        
        if not epub_files:
            print(f"No EPUB files found in: {directory}")
            return
        
        print(f"Found {len(epub_files)} EPUB file(s) to convert:")
        for epub_file in epub_files:
            print(f"  - {epub_file}")
        
        print("\nStarting batch conversion...")
        
        successful = 0
        failed = 0
        
        for epub_file in epub_files:
            if convert_single_epub(str(epub_file)):
                successful += 1
            else:
                failed += 1
            print()  # Add spacing between conversions
        
        print(f"Batch conversion completed:")
        print(f"  ✓ Successful: {successful}")
        print(f"  ✗ Failed: {failed}")
        
    except Exception as e:
        print(f"Error during batch conversion: {e}")


def main():
    """Main function to handle command line arguments and execute conversion."""
    parser = argparse.ArgumentParser(
        description="Convert EPUB files to PDF format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python epub_to_pdf.py book.epub
  python epub_to_pdf.py book.epub output.pdf
  python epub_to_pdf.py --batch /path/to/epub/files
  python epub_to_pdf.py --batch --recursive /path/to/epub/files
        """
    )
    
    parser.add_argument(
        'epub_file',
        nargs='?',
        help='Path to the EPUB file to convert'
    )
    
    parser.add_argument(
        'output_pdf',
        nargs='?',
        help='Output PDF file path (optional)'
    )
    
    parser.add_argument(
        '--batch',
        metavar='DIRECTORY',
        help='Convert all EPUB files in the specified directory'
    )
    
    parser.add_argument(
        '--recursive',
        action='store_true',
        help='Search subdirectories recursively when using --batch'
    )
    
    parser.add_argument(
        '--install',
        action='store_true',
        help='Install the epub2pdf library'
    )
    
    args = parser.parse_args()
    
    # Handle installation first (before checking for library)
    if args.install:
        install_epub2pdf()
        return
    
    # Check if epub2pdf is available
    if not import_epub2pdf():
        print("epub2pdf library not found. Installing...")
        install_epub2pdf()
        # Try to import again after installation
        if not import_epub2pdf():
            print("Failed to import epub2pdf after installation. Please try again.")
            sys.exit(1)
    
    # Handle batch conversion
    if args.batch:
        convert_batch_epub(args.batch, args.recursive)
        return
    
    # Handle single file conversion
    if args.epub_file:
        convert_single_epub(args.epub_file, args.output_pdf)
    else:
        parser.print_help()


if __name__ == "__main__":
    main() 