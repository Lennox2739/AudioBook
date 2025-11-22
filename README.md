> **Note:** This project is now also included in the [python-projects](https://github.com/Lennox2739/python-projects) repository as part of a consolidated collection of Python projects.

# 🎵 AudioBook - PDF to Audiobook Converter

A Python-based text-to-speech application that converts PDF files into audiobooks with customizable voice and speed settings. Perfect for converting documents, research papers, and ebooks into accessible audio format.

## Features

- **🎯 PDF Text Extraction**: Efficiently extracts text from PDF files with progress tracking
- **🎙️ Multiple Voice Options**: Support for different system voices (gender, accent variations)
- **⚡ Adjustable Speed**: Speech rate control from 50 to 300 words per minute
- **📊 Progress Tracking**: Real-time feedback during extraction and conversion
- **❌ Error Handling**: Comprehensive error management with user-friendly messages
- **💻 CLI Interface**: Simple command-line interface for easy use

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Lennox2739/AudioBook.git
cd AudioBook
```

2. Install dependencies:
```bash
pip install PyPDF2 pyttsx3
```

## Usage

### Basic Usage

```bash
python audio_book.py
```

Then follow the interactive prompts:
- Enter the path to your PDF file
- Specify desired speech speed (50-300, default 150)
- Select voice ID (0 or 1)
- The audiobook will be generated as `{pdf_name}_audiobook.mp3`

### Example Output

```
🎵 PDF to Audiobook Converter

🎙️ Available Voices:
 0: Microsoft Zira Desktop
 1: Microsoft David Desktop

Enter PDF path: documents/thesis.pdf
Enter speed (50-300, default 150): 150
Enter voice ID (0 or 1): 0

📖 Processing: documents/thesis.pdf
 Extracting: 100%
 Converting to audio...
✓ Audiobook created: thesis_audiobook.mp3
```

## Next Steps for Enhancement

### Priority 1: Core Functionality

1. **Create `requirements.txt`**
   - Add project dependencies for easy installation
   - Lock versions for reproducibility
   - Command: `pip freeze > requirements.txt`

2. **Implement `chapters` Parameter**
   - Split audio output by PDF chapters
   - Create separate audio files per chapter
   - Add chapter naming based on PDF structure
   - Use metadata or content analysis to detect chapters

3. **Add `requirements.txt` Documentation**
   - Create setup guide for Windows, Linux, and macOS
   - Document pyttsx3 system voice installation
   - Provide troubleshooting for platform-specific issues

### Priority 2: Code Quality & Testing

4. **Unit Tests**
   - Use `pytest` framework for testing
   - Test PDF extraction with various file formats
   - Mock text-to-speech engine for reliable tests
   - Aim for 80%+ code coverage
   - Test error handling paths

5. **Add Logging**
   - Replace print statements with logging module
   - Support different log levels (DEBUG, INFO, WARNING, ERROR)
   - Write logs to file for debugging
   - Add timestamp and function names to logs

### Priority 3: User Experience

6. **Configuration File Support**
   - Add `config.ini` or `config.json` for default settings
   - Save user preferences (default speed, voice, output path)
   - Support environment variables for batch processing

7. **Batch Processing**
   - Process multiple PDFs in a directory
   - Add command-line arguments using `argparse`
   - Support recursive directory processing
   - Parallel processing for multiple files

8. **GUI Interface**
   - Create graphical interface using `tkinter` or `PyQt`
   - Drag-and-drop PDF support
   - Real-time preview of voice selection
   - Output folder browser

### Priority 4: Advanced Features

9. **Output Format Options**
   - Support multiple output formats (MP3, WAV, OGG)
   - Bitrate selection for file size optimization
   - Audio metadata (title, author, cover art)

10. **Advanced Text Processing**
    - OCR support for scanned PDFs using `pytesseract`
    - Text preprocessing (remove headers, footers, page numbers)
    - Language detection for multilingual PDFs
    - Pronunciation dictionary for technical terms

11. **Performance Optimization**
    - Implement caching for repeated conversions
    - Add option to resume interrupted conversions
    - Support streaming for large PDF files
    - Background processing with progress notifications

### Priority 5: Distribution & Documentation

12. **Comprehensive Documentation**
    - Add API documentation with docstring examples
    - Create video tutorial for setup and usage
    - Add screenshots and GIFs to README
    - Document all configuration options
    - Create troubleshooting guide

13. **GitHub Actions CI/CD**
    - Automated testing on push
    - Code quality checks with `pylint` or `flake8`
    - Automated version bumping and releases
    - Deploy to PyPI for pip installation

14. **Package Distribution**
    - Setup `setup.py` for PyPI distribution
    - Create standalone executable using `PyInstaller`
    - Docker containerization for easy deployment
    - Cross-platform testing matrix

## Project Structure

```
AudioBook/
├── audio_book.py          # Main application file
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── tests/                 # Unit tests
│   ├── test_extraction.py
│   └── test_conversion.py
├── docs/                  # Documentation
│   └── SETUP_GUIDE.md
└── config.ini             # Configuration file (future)
```

## Known Limitations

- Windows-focused voice options (limited on Linux/macOS)
- Single-threaded processing (may be slow for large PDFs)
- No OCR support for scanned documents
- Output file path customization limited

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Author

**Lennox2739** - Student & Aspiring Software Developer

## Support

If you encounter any issues, please open a GitHub issue with:
- Your Python version
- Operating system
- Steps to reproduce the problem
- Error messages (if any)
