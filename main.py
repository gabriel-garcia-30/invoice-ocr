import json
import os
from invoice_processor import InvoiceImageProcessor
from extractor import InvoiceDataExtractor

def procesar_factura(ruta_imagen, guardar_json=True):
    """Procesa una factura desde imagen y extrae datos estructurados"""
    print(f"\n Procesando: {ruta_imagen}")
    
    try:
        # 1. Preprocesar imagen
        print("    Mejorando calidad de imagen...")
        processor = InvoiceImageProcessor()
        imagen_procesada = processor.preprocess(ruta_imagen)
        
        # 2. Extraer texto con OCR
        print("    Leyendo texto con OCR...")
        extractor = InvoiceDataExtractor()
        texto_extraido = extractor.extract_text(imagen_procesada)
        
        # 3. Extraer datos estructurados
        print("    Extrayendo información clave...")
        datos_factura = extractor.extract_invoice_data(texto_extraido)
        
        # 4. Mostrar resultados
        print("\n" + "="*50)
        print(" DATOS EXTRAÍDOS:")
        print("="*50)
        for clave, valor in datos_factura.items():
            if valor:
                print(f"   {clave.upper()}: {valor}")
            else:
                print(f"   {clave.upper()}:  No encontrado")
        
        # 5. Guardar en JSON
        if guardar_json:
            os.makedirs("output", exist_ok=True)
            nombre_json = f"output/{os.path.basename(ruta_imagen).split('.')[0]}.json"
            with open(nombre_json, 'w', encoding='utf-8') as f:
                json.dump(datos_factura, f, indent=2, ensure_ascii=False)
            print(f"\n Datos guardados en: {nombre_json}")
        
        return datos_factura
    
    except Exception as e:
        print(f"    Error: {e}")
        return None

def main():
    """Función principal del programa"""
    print("\n" + "="*50)
    print("   SISTEMA OCR PARA FACTURAS")
    print("="*50)
    
    # Crear carpetas necesarias
    os.makedirs("samples", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    
    # Buscar imágenes en samples
    imagenes = [f for f in os.listdir("samples") if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    if imagenes:
        print(f"\n Imágenes encontradas: {len(imagenes)}")
        for i, img in enumerate(imagenes, 1):
            print(f"   {i}. {img}")
        
        # Procesar todas las imágenes
        for img in imagenes:
            procesar_factura(f"samples/{img}")
            print("\n" + "-"*50)
    else:
        print("\n No hay imágenes en la carpeta 'samples'")
        print("    Ruta actual: " + os.path.abspath("samples"))
        print("\n   Pasos para agregar una imagen:")
        print("   1. Copia una imagen de factura en la carpeta 'samples'")
        print("   2. O crea un archivo de texto en 'samples' y toma captura")
        print("   3. Vuelve a ejecutar: python main.py")

if __name__ == "__main__":
    main()