from pypdf import PdfReader, PdfWriter

merger = PdfWriter()

pdf_files_to_merge = []

for pdf_file in pdf_files_to_merge:
    book = PdfReader(pdf_file)
    merger.append(book)

merger.write('op.pdf')