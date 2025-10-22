from PIL import Image

from Projects.CONSTS.consts import PATH_png, PATH_pdf
import os

def png_to_pdf(input_path, output_path=None):
    """
    Konwertuje plik PNG do PDF.

    :param input_path: ścieżka do pliku PNG
    :param output_path: ścieżka do pliku PDF
    """
    try:

        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Nie znaleziono pliku: {input_path}")

        image = Image.open(input_path)

        if not output_path:
            base = os.path.splitext(input_path)[0]
            output_path = base + ".pdf"

        image.save(output_path, "PDF")
        print(f"✅ Zapisano PDF: {output_path}")

    except Exception as e:
        print(f"Błąd podczas konwersji: {e}")
