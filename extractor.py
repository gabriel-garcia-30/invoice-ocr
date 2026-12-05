import pytesseract
import re
import sys

# Configurar ruta de Tesseract en Windows
if sys.platform == "win32":
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class InvoiceDataExtractor:
    def __init__(self):
        self.lang = 'eng'
    
    def extract_text(self, image):
        # Configuración para mejorar precisión
        config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,:/-$€ '
        text = pytesseract.image_to_string(image, lang=self.lang, config=config)
        return text
    
    def extract_invoice_data(self, text):
        data = {
            "invoice_number": None,
            "date": None,
            "total": None,
            "tax": None,
            "subtotal": None,
            "vendor_nif": None,
            "customer_nif": None
        }
        
        # Número de factura
        patterns_inv = [
            r'FACTURA\s*N[Uúu]m\.?\s*:?\s*([A-Z0-9\-]+)',
            r'N[Uúu]mero\s*de\s*factura\s*:?\s*([A-Z0-9\-]+)',
            r'INV[-_]?\d+'
        ]
        for pattern in patterns_inv:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                data["invoice_number"] = match.group(1) if match.lastindex else match.group()
                break
        
        # Fecha
        date_match = re.search(r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', text)
        if date_match:
            data["date"] = date_match.group(1)
        
        # Total
        total_match = re.search(r'TOTAL[^\d]*(\d{1,3}(?:[.,]\d{3})*(?:[.,]\d{1,2})?)', text, re.IGNORECASE)
        if total_match:
            total_str = total_match.group(1).replace('.', '').replace(',', '.')
            try:
                data["total"] = float(total_str)
            except:
                pass
        
        # IVA
        tax_match = re.search(r'IVA\s*(\d{1,2}[.,]?\d{0,2})%', text, re.IGNORECASE)
        if tax_match:
            tax_str = tax_match.group(1).replace(',', '.')
            try:
                data["tax"] = float(tax_str)
            except:
                pass
        
        # NIF
        nif_match = re.findall(r'\b([A-Za-z]\d{7}[A-Za-z]|\d{8}[A-Za-z])\b', text)
        if nif_match:
            data["vendor_nif"] = nif_match[0]
            if len(nif_match) > 1:
                data["customer_nif"] = nif_match[1]
        
        return data