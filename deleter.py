from pypdf import PdfReader, PdfWriter

reader = PdfReader(".pdf")
deleter = PdfWriter()

reader.remove_page(0)

for page in reader.pages:
    deleter.add_page(page)

with open('op.pdf', 'wb') as f:
    deleter.write(f)