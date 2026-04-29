# Python Development Reference

## Project Structure
```
project/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── core/
│       ├── __init__.py
│       └── logic.py
├── tests/
│   ├── __init__.py
│   └── test_core.py
├── requirements.txt
├── setup.py
├── README.md
└── .gitignore
```

## Style Guide (PEP 8)
- 4 spaces per indentation level
- 79 character line limit (99 for docstrings)
- Two blank lines between top-level definitions
- One blank line between methods in a class
- imports: standard → third-party → local (separated by blank line)

## Package Management
```bash
pip install -r requirements.txt
pip install pipenv  # alternative
```

## Testing
```bash
python3 -m pytest tests/ -v --cov=src
python3 -m pytest tests/ -v --tb=short
```

## Common Patterns
- Type hints with `typing` module
- Context managers for resource handling
- Dataclasses for data containers
- FastAPI/Flask for web APIs
