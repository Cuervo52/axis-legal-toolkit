# Axis Legal Toolkit

Python utilities for extracting article headings and judicial metadata from Mexican legal texts. Adapted from parsing work in AXISVÍA. The library operates on plain text locally and does not require an API key.

## Usage

Requires Python 3.10 or later.

```sh
python -m pip install .
python -m axis_legal_toolkit legislation example.txt
python -m axis_legal_toolkit judgment example.txt
python -m unittest discover -s tests
```

```python
from axis_legal_toolkit import parse_legislation, parse_judgment

articles = parse_legislation("Artículo 1o. Disposición de ejemplo.").articles
metadata = parse_judgment("EXPEDIENTE: 123/2025")
```

The parser is heuristic: it does not establish legal validity, identify every citation, anonymize documents or verify the current version of legislation. Review extracted results against the original source. Input documents are not included.

## Citation extraction

```python
from axis_legal_toolkit.citations import extract_citations

for citation in extract_citations("Conforme al artículo 12-A."):
    print(citation.number, citation.start, citation.end)
```

Offsets refer to Python string indices in the original input. Only explicit article references are recognized; lists and implicit references are not fully supported.

Try the synthetic fixtures in `examples/`:

```sh
python -m axis_legal_toolkit legislation examples/legislation.txt
python -m axis_legal_toolkit judgment examples/judgment.txt
```

## Español

Biblioteca para segmentar artículos y extraer metadatos de sentencias mexicanas a partir de texto plano. Funciona localmente, sin servicios externos. Los resultados requieren revisión; no constituyen asesoría jurídica ni certifican la vigencia de una norma.

## Contributing

Report reproducible parsing errors with synthetic or appropriately anonymized examples. Do not submit confidential case records or personal data.
