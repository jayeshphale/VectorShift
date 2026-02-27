import sys
try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("Please install pypdf or PyPDF2")
        sys.exit(1)

with open("pdf_out.txt", "w", encoding="utf-8") as f:
    reader = PdfReader(sys.argv[1])
    for i, page in enumerate(reader.pages):
        f.write(f"--- Page {i+1} ---\n")
        f.write(page.extract_text() + "\n")
print("Extraction complete.")
