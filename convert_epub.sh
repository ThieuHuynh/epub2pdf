#!/bin/bash

# EPUB to PDF Converter Shell Script
# This script provides a simple interface to convert EPUB files to PDF

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to show usage
show_usage() {
    echo "EPUB to PDF Converter"
    echo ""
    echo "Usage:"
    echo "  $0 <epub_file> [output_pdf]"
    echo "  $0 --batch <directory>"
    echo "  $0 --install"
    echo "  $0 --help"
    echo ""
    echo "Examples:"
    echo "  $0 book.epub"
    echo "  $0 book.epub output.pdf"
    echo "  $0 --batch ./epub_files"
    echo "  $0 --install"
    echo ""
    echo "Options:"
    echo "  --batch    Convert all EPUB files in the specified directory"
    echo "  --install  Install the epub2pdf library"
    echo "  --help     Show this help message"
}

# Function to install epub2pdf
install_epub2pdf() {
    print_info "Installing epub2pdf library..."
    pip install git+https://github.com/mashu3/epub2pdf.git
    if [ $? -eq 0 ]; then
        print_success "epub2pdf library installed successfully!"
    else
        print_error "Failed to install epub2pdf library"
        exit 1
    fi
}

# Function to convert single file
convert_single() {
    local epub_file="$1"
    local output_pdf="$2"
    
    if [ ! -f "$epub_file" ]; then
        print_error "EPUB file not found: $epub_file"
        exit 1
    fi
    
    if [[ ! "$epub_file" =~ \.epub$ ]]; then
        print_error "File is not an EPUB: $epub_file"
        exit 1
    fi
    
    print_info "Converting: $(basename "$epub_file")"
    
    if [ -n "$output_pdf" ]; then
        python3 convert_epub.py "$epub_file" "$output_pdf"
    else
        python3 convert_epub.py "$epub_file"
    fi
}

# Function to convert batch
convert_batch() {
    local directory="$1"
    
    if [ ! -d "$directory" ]; then
        print_error "Directory not found: $directory"
        exit 1
    fi
    
    print_info "Converting all EPUB files in: $directory"
    python3 convert_epub.py --batch "$directory"
}

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed or not in PATH"
    exit 1
fi

# Check if convert_epub.py exists
if [ ! -f "convert_epub.py" ]; then
    print_error "convert_epub.py script not found in current directory"
    exit 1
fi

# Parse command line arguments
case "$1" in
    --help|-h)
        show_usage
        exit 0
        ;;
    --install)
        install_epub2pdf
        exit 0
        ;;
    --batch)
        if [ -z "$2" ]; then
            print_error "Please specify a directory for batch conversion"
            show_usage
            exit 1
        fi
        convert_batch "$2"
        ;;
    "")
        show_usage
        exit 1
        ;;
    *)
        convert_single "$1" "$2"
        ;;
esac 