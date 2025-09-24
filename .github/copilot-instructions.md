# Copilot Instructions for simple-healthcare

## Project Overview
This repository is a Python-based healthcare data processing toolkit focused on extracting gene-related information from PDF medical reports. It leverages modern AI/ML libraries for document parsing and context extraction.

## Architecture & Key Components
- `Gene_Agent.py`: Defines the main agent logic using `dspy` for signature-based extraction of gene variants and context from PDF files. Uses a chain-of-thought approach for reasoning.
- `pdf_ingestion.py`: Loads and parses PDF documents using `langchain_community`'s `PyPDFLoader`. Custom page delimiters are used for improved parsing.
- `main.py`: Entry point for basic execution/testing. Extend as needed for CLI or workflow orchestration.
- `data/`: Contains sample PDF reports for testing and development.

## Developer Workflows
- **Python Version**: Project requires Python 3.10+ (`.python-version` and `pyproject.toml`).
- **Dependencies**: Managed via `pyproject.toml`. Use `pip install -r uv.lock` or `pip install .` for setup.
- **Testing**: No formal test suite detected. Validate changes by running scripts directly (e.g., `python Gene_Agent.py`).
- **Debugging**: Print statements are used for output inspection. For PDF parsing, inspect `docs[0].page_content` in `pdf_ingestion.py`.

## Patterns & Conventions
- **Agent Design**: Agents are implemented as `dspy.Module` classes with explicit input/output signatures.
- **PDF Parsing**: Use `PyPDFLoader` with custom `pages_delimiter` for consistent page boundaries.
- **Data Flow**: PDF files are loaded, parsed, and passed to agent modules for extraction.
- **Extensibility**: Add new extraction logic by defining additional `dspy.Signature` classes and modules.

## Integration Points
- **External Libraries**: Relies on `dspy`, `langchain_community`, `mlflow`, and `pypdf`.
- **MLflow**: Imported but not yet integrated; consider using for experiment tracking if expanding ML workflows.

## Example Usage
```python
from Gene_Agent import PDFExtractor
extractor = PDFExtractor()
result = extractor.forward(pdf_file="./data/sample_report.pdf")
print(result)
```

## Recommendations for AI Agents
- Follow the agent/module pattern in `Gene_Agent.py` for new extraction tasks.
- Use the custom page delimiter when parsing PDFs for consistency.
- Reference `pyproject.toml` for dependency management and required Python version.
- Place sample/test PDFs in the `data/` directory.

---
For questions or missing details, review `Gene_Agent.py`, `pdf_ingestion.py`, and `pyproject.toml` for current conventions.
