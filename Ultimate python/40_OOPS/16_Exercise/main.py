# Merge all PDFs

from PyPDF2 import PdfWriter
import os

merger = PdfWriter()

folder = "pdfs"

files = sorted([
    file for file in os.listdir(folder)
    if file.lower().endswith(".pdf")
])

for pdf in files:
    merger.append(os.path.join(folder, pdf))

merger.write("pdfs/merged-pdf.pdf")
merger.close()

print("PDFs merged successfully!")
