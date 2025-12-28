# Universal Document Exporter

English | [中文](README.md)

## Project Overview

A multi-format document export toolkit that converts structured data (JSON/CSV) into deliverable document formats (Word/PDF/HTML) while maintaining style consistency, solving the standardization problem of result delivery. Can be adapted to scientific literature processing, resume parsing, and other scenarios.

## Quick Start

### Installation

```bash
# 1. Clone the repository
git clone <repository-url>
cd final_work1

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Generate all formats using default template
python main.py -i tests/test_data/test1/sample-1.json

# Generate Word document with specified template
python main.py -i data.json -t my_template -f word

# Generate multiple formats
python main.py -i data.json -t my_template -f word pdf html
```

For more usage examples, please refer to: [Detailed Usage Documentation](main_使用文档.md)

## Documentation Navigation

- 📖 [Detailed Usage Guide](main_使用文档.md) - Complete usage examples and feature introduction
- 📝 [Template Registration Guide](模板注册说明.md) - Template management system documentation
- 🏗️ [Project Structure](descriptionFile/struction_description.md) - Complete project directory structure
- 🔧 [PDF Environment Configuration](WeasyPrint%20_config/PDF环境配置说明.md) - WeasyPrint/PDF generation environment setup
- 💻 [Implementation Logic](descriptionFile/guide1.md) - Technical implementation details
- 🧪 [Testing Documentation](tests/README.md) - Test-related documentation

## Features

### Core Features

1. **Multi-Format Support**
   - Input formats: JSON, CSV
   - Output formats: Word (.docx), PDF (.pdf), HTML (.html)

2. **Custom Templates**
   - Support for Word/PDF/HTML templates
   - Placeholder system: `{{title}}`, `{{table:data}}`, `{{chart:data:line}}`, `{{image:logo}}`
   - Template version management (named as "template_name_version_timestamp")

3. **Dynamic Data Filling**
   - Tables: Automatic column matching with cell merging support
   - Charts: Generate line/bar charts based on data
   - Images: Support Base64 encoding and local file paths

4. **Batch Export**
   - Parallel processing support to avoid memory overflow
   - Large file chunk processing

5. **Format Validation**
   - Data filling completeness check
   - Link validity verification
   - Style consistency check

## Configuration

Edit the `config/config.yaml` configuration file to set paths and parameters:

```yaml
# Path configuration
paths:
  input_dir: "templateFile/input"
  output_dir: "templateFile/output"
  template_dir: "templateFile/templates"

# Export configuration
export:
  default_format: "word"
  max_parallel_tasks: 4
  chunk_size: 1024

# Template configuration
template:
  default_version: "latest"
  auto_increment_version: true
```

## Command Line Usage

### Basic Usage

```bash
# Generate all formats (Word, PDF, HTML) with default template
python main.py -i tests/test_data/test1/sample-1.json

# Specify output format
python main.py -i data.json -f word
python main.py -i data.json -f word pdf html

# Use registered template
python main.py -i data.json -t my_template -f word

# Upload template
python main.py --upload-template template.docx -t my_template --format-type word --change-log "Initial version"
```

### Python API Usage

```python
from pathlib import Path
from src.core.exporter import DocumentExporter

# Initialize exporter
exporter = DocumentExporter()

# Export from file
result = exporter.export_document(
    data=Path("data.json"),
    template_name="my_template",  # Or None for default template
    output_format="word"
)

print(f"Export status: {result.status}")
print(f"Output file: {result.result_file}")
```

For detailed usage examples, please refer to: [Detailed Usage Documentation](main_使用文档.md)

## Project Structure

```
final_work1/
├── config/                      # Configuration files
│   └── config.yaml             # Main configuration file
├── src/                         # Source code
│   ├── core/                   # Core modules
│   │   ├── exporter.py         # Main export interface
│   │   ├── data_processor.py   # Data processor
│   │   ├── template_manager.py # Template manager
│   │   └── validator.py        # Format validator
│   ├── exporters/              # Exporters (Word/PDF/HTML)
│   ├── processors/             # Data processors (tables/charts/images)
│   ├── utils/                  # Utility functions
│   └── models/                 # Data models
├── templateFile/                # Data storage
│   ├── input/                  # Input data (JSON/CSV)
│   ├── output/                 # Output results
│   │   ├── result/            # Generated documents
│   │   ├── log/               # Export logs
│   │   └── problems/          # Error logs
│   └── templates/             # Template files
│       ├── word/              # Word templates
│       ├── html/              # HTML templates
│       ├── pdf/               # PDF templates (HTML)
│       └── metadata/          # Template metadata
├── tests/                      # Test code and data
├── descriptionFile/            # Project documentation
├── WeasyPrint _config/         # PDF environment configuration
├── main.py                     # Command line entry point
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

For detailed structure description, please refer to: [Project Structure Documentation](descriptionFile/struction_description.md)

## Placeholder System

### Text Placeholders
- `{{title}}` - Title
- `{{content}}` - Content

### Table Placeholders
- `{{table:data}}` - Table data

### Chart Placeholders
- `{{chart:data:line}}` - Line chart
- `{{chart:data:bar}}` - Bar chart

### Image Placeholders
- `{{image:logo}}` - Image

## Output Files

Each export generates three files (saved in `templateFile/output/result/`, `templateFile/output/log/`, `templateFile/output/problems/` directories):

1. **result_{timestamp}.{ext}** - Exported document file
2. **log_{timestamp}.txt** - Export report (file size, page count, generation time)
3. **problems_{timestamp}.txt** - Error log (format errors, missing data warnings)

## Technology Stack

- **Python 3.8+**
- **python-docx** - Word document generation
- **weasyprint** - HTML to PDF conversion
- **jinja2** - Template rendering engine
- **pandas** - CSV data processing
- **matplotlib** - Chart generation
- **pillow** - Image processing
- **PyPDF2** - PDF file processing

## Core Features

### 1. Multi-Format Support
- **Input formats**: JSON, CSV
- **Output formats**: Word (.docx), PDF (.pdf), HTML (.html)
- Support for batch generation of multiple formats

### 2. Template System
- Support for custom Word/PDF/HTML templates
- Template version management (automatic version control)
- Placeholder system: `{{title}}`, `{{table:data}}`, `{{chart:data:line}}`, `{{image:logo}}`
- Support for default templates (no-template mode)

### 3. Dynamic Data Filling
- **Tables**: Automatic column matching with cell merging support
- **Charts**: Auto-generate line/bar charts based on data (matplotlib)
- **Images**: Support Base64 encoding and local file paths

### 4. Advanced Features
- Batch export (parallel processing to avoid memory overflow)
- Document encryption (PDF/Word password protection)
- Format validation (data integrity, link validity, style consistency)
- Large file chunk processing

## Important Notes

### PDF Generation (Windows)

WeasyPrint requires GTK+ runtime libraries on Windows. If you encounter PDF generation issues, please refer to:

- [PDF Environment Configuration](WeasyPrint%20_config/PDF环境配置说明.md)
- [Quick Setup Guide](WeasyPrint%20_config/QUICK_SETUP.md)
- [Windows Specific Configuration](WeasyPrint%20_config/WEASYPRINT_WINDOWS_SETUP.md)

### Virtual Environment

It is recommended to use a virtual environment to isolate dependencies:

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Development Notes

### Interface Design

- **Input**: `dict` or `Path` object
- **Output**: `ExportResult` object (contains standardized file paths)
- **Configuration**: Managed through YAML files

### Code Standards

- Modular design for easy extension
- Unified error handling and logging
- Complete type hints

For more technical details, please refer to: [Implementation Logic Documentation](descriptionFile/guide1.md)

## License

MIT License

## Author

AI Training Final Work

