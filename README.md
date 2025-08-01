# EPUB to PDF Converter

A Python script to convert EPUB files to PDF format using the epub2pdf library. This tool supports both single file conversion and batch processing of multiple EPUB files.

## Features

- ✅ Convert single EPUB files to PDF
- ✅ Batch conversion of multiple EPUB files
- ✅ Recursive directory scanning
- ✅ Automatic library installation
- ✅ Comprehensive error handling
- ✅ Progress reporting and status updates
- ✅ Cross-platform compatibility (Windows, macOS, Linux)

## Installation

### Prerequisites

- Python 3.6 to 3.12 (Python 3.13+ has compatibility issues)
- pip (Python package installer)

**Note**: Python 3.13+ users may experience compatibility issues due to the removal of the `imghdr` module. Consider using Python 3.11 or 3.12 for optimal compatibility.

### Method 1: Using Virtual Environment (Recommended)

This project includes a virtual environment. Activate it first:

```bash
# Activate the virtual environment
source venv/bin/activate

# Install the epub2pdf library
python convert_epub.py --install

# Or using the shell script
./convert_epub.sh --install
```

### Method 2: Using the Script (Auto-install)

The script can automatically install the required library:

```bash
# Install the epub2pdf library
python convert_epub.py --install

# Or using the shell script
./convert_epub.sh --install
```

### Method 2: Manual Installation

```bash
pip install git+https://github.com/mashu3/epub2pdf.git
```

### Method 3: Using requirements.txt

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

#### Single File Conversion

```bash
# Activate virtual environment (recommended)
source venv/bin/activate

# Convert a single EPUB file (output will be book.pdf)
python convert_epub.py book.epub

# Convert with custom output filename
python convert_epub.py book.epub my_output.pdf

# Using the shell script
./convert_epub.sh book.epub
./convert_epub.sh book.epub my_output.pdf
```

#### Batch Conversion

```bash
# Activate virtual environment (recommended)
source venv/bin/activate

# Convert all EPUB files in a directory
python convert_epub.py --batch /path/to/epub/files

# Convert all EPUB files recursively (including subdirectories)
python convert_epub.py --batch --recursive /path/to/epub/files

# Using the shell script
./convert_epub.sh --batch /path/to/epub/files
```

#### Help and Options

```bash
# Show help
python convert_epub.py --help
./convert_epub.sh --help
```

### Python API

You can also use the functions directly in your Python code:

```python
from convert_epub import convert_single_epub, convert_batch_epub

# Convert a single file
success = convert_single_epub("book.epub", "output.pdf")

# Convert all EPUB files in a directory
convert_batch_epub("/path/to/epub/files", recursive=True)
```

## Examples

### Example 1: Convert a Single Book

```bash
# Navigate to your EPUB file directory
cd ~/Documents/Books

# Convert a single EPUB file
python convert_epub.py "The Great Gatsby.epub"

# Output: The Great Gatsby.pdf
```

### Example 2: Batch Convert a Library

```bash
# Convert all EPUB files in your library
python convert_epub.py --batch ~/Documents/BookLibrary

# This will convert all .epub files in the BookLibrary directory
```

### Example 3: Recursive Conversion

```bash
# Convert all EPUB files in directory and subdirectories
python convert_epub.py --batch --recursive ~/Documents/Books

# This will find and convert EPUB files in:
# ~/Documents/Books/
# ~/Documents/Books/Fiction/
# ~/Documents/Books/Non-Fiction/
# etc.
```

## File Structure

```
epub2pdf/
├── convert_epub.py         # Main Python script (renamed from epub_to_pdf.py)
├── convert_epub.sh         # Shell script wrapper
├── requirements.txt        # Python dependencies
└── README_epub_to_pdf.md  # This file
```

## Output

The script provides detailed feedback during conversion:

```
Converting: book.epub
Output: book.pdf
✓ Successfully converted: book.epub -> book.pdf
```

For batch operations:

```
Found 3 EPUB file(s) to convert:
  - book1.epub
  - book2.epub
  - book3.epub

Starting batch conversion...

Converting: book1.epub
Output: book1.pdf
✓ Successfully converted: book1.epub -> book1.pdf

Converting: book2.epub
Output: book2.pdf
✓ Successfully converted: book2.epub -> book2.pdf

Converting: book3.epub
Output: book3.pdf
✓ Successfully converted: book3.epub -> book3.pdf

Batch conversion completed:
  ✓ Successful: 3
  ✗ Failed: 0
```

## Troubleshooting

### Common Issues

#### 1. "epub2pdf library not found" Error

**Solution**: Install the library using one of the installation methods above.

```bash
python convert_epub.py --install
```

#### 2. "Permission denied" Error

**Solution**: Make the shell script executable:

```bash
chmod +x convert_epub.sh
```

#### 3. "File is not an EPUB" Error

**Solution**: Ensure the file has a `.epub` extension and is a valid EPUB file.

#### 4. Conversion Fails

**Possible causes and solutions**:
- Corrupted EPUB file: Try opening the EPUB in an e-reader to verify it's valid
- Insufficient disk space: Check available disk space
- File permissions: Ensure you have read/write permissions
- Large file size: Some very large EPUB files may take longer to convert

#### 5. Python Not Found

**Solution**: Ensure Python 3 is installed and in your PATH:

```bash
python3 --version
# or
python --version
```

#### 6. Python 3.13+ Compatibility Issues

**Symptoms**: `ModuleNotFoundError: No module named 'imghdr'`

**Solution**: The epub2pdf library is not compatible with Python 3.13+ due to the removal of the `imghdr` module.

```bash
# Use Python 3.11 or 3.12 instead
python3.11 -m venv venv
source venv/bin/activate
pip install git+https://github.com/mashu3/epub2pdf.git
```

Or install Python 3.12:
```bash
# On macOS with Homebrew
brew install python@3.12

# Create virtual environment with Python 3.12
python3.12 -m venv venv
source venv/bin/activate
pip install git+https://github.com/mashu3/epub2pdf.git
```

### Getting Help

If you encounter issues:

1. Check the error messages for specific details
2. Verify the EPUB file is valid by opening it in an e-reader
3. Ensure you have sufficient disk space
4. Try converting a different EPUB file to isolate the issue

## Technical Details

### Dependencies

- **epub2pdf**: The core conversion library from GitHub
- **pathlib**: For cross-platform path handling
- **argparse**: For command-line argument parsing

### How It Works

1. The script parses command-line arguments
2. Validates input files and directories
3. Uses the epub2pdf library to convert EPUB to PDF
4. Provides progress feedback and error handling
5. Reports conversion results

### Performance

- Single file conversion: Typically 10-60 seconds depending on file size
- Batch conversion: Processes files sequentially to avoid memory issues
- Memory usage: Moderate, scales with EPUB file size

## License

This script is provided as-is for educational and personal use. The epub2pdf library is subject to its own license terms.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.
