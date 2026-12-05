import cv2
import numpy as np

class InvoiceImageProcessor:
    @staticmethod
    def preprocess(image_path):
        # Cargar imagen
        img = cv2.imread(image_path)
        
        if img is None:
            raise Exception(f"No se pudo cargar la imagen: {image_path}")
        
        # Convertir a grises
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Reducir ruido
        denoised = cv2.bilateralFilter(gray, 9, 75, 75)
        
        # Binarización
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Redimensionar si es muy grande
        height, width = binary.shape
        if width > 1500:
            scale = 1500 / width
            new_width = int(width * scale)
            new_height = int(height * scale)
            binary = cv2.resize(binary, (new_width, new_height))
        
        return binary