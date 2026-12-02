
from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path

path = Path("/Users/diksha/Desktop/PYTHON/sample pdf/07-Diameter.pdf")
output_folder = Path("output/images")
output_folder.mkdir(parent=True,exist_ok=True)

reader = PdfReader(path)
print(f"Number of the pages in the PDF: {len(reader.pages)}")
print(f"Extracting images from {path} and saving to {output_folder}")

with open(path, "w", encoding="utf-8") as file: