# Invoice OCR - Structured Data Extraction from Invoice Images

Python tool that reads invoice images, improves them with OpenCV and extracts key fields with Tesseract OCR and regular expressions. Results are saved as JSON.

## Pipeline

1. **Preprocessing (OpenCV):** grayscale, bilateral noise filter, Otsu binarization and resizing
2. **OCR (Tesseract):** text extraction with a character whitelist
3. **Parsing (regex):** invoice number, date, total, VAT rate and tax IDs (NIF)
4. **Output:** one JSON file per invoice in `output/`

## Extracted fields

`invoice_number`, `date`, `total`, `tax`, `subtotal`, `vendor_nif`, `customer_nif`

## Tech stack

Python · OpenCV · Tesseract OCR (pytesseract) · NumPy · Pillow · Regular expressions

## Project structure

```
main.py               Entry point: processes every image in samples/
invoice_processor.py  Image preprocessing with OpenCV
extractor.py          OCR and field extraction with regex
samples/              Example invoice images
output/               Extracted JSON results
```

## Setup

1. Install Tesseract OCR:
   - Windows: installer from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki) (default path `C:\Program Files\Tesseract-OCR\tesseract.exe`)
   - Linux: `sudo apt install tesseract-ocr`
2. Create a virtual environment and install dependencies:

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
```

## Usage

Put `.jpg`, `.jpeg` or `.png` invoices in `samples/` and run:

```bash
python main.py
```

## Example output

```json
{
  "invoice_number": "INV-001",
  "date": "15/03/2024",
  "total": null,
  "tax": null,
  "subtotal": null,
  "vendor_nif": null,
  "customer_nif": null
}
```

## Roadmap

- Support both `1.210,00` and `1,210.00` number formats
- Add `%` and accented characters to the OCR whitelist
- Extract subtotal and Mexican RFC
- PDF input with `pdf2image`

## Author

Gabriel Ortiz García - Software Engineering, Universidad Politécnica de Santa Rosa Jáuregui (UPSRJ)

## License

MIT
