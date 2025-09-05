from pypdf import PdfReader, PdfWriter
import re

def parse_structure(txt_path):
    structure = []
    with open(txt_path, 'r', encoding='utf-8') as f:
        for line in f:
            # Normalize tabs and remove newline
            line = line.replace('    ', '\t').rstrip()
            if not line.strip():
                continue

            # Count indentation (tab = depth)
            depth = line.count('\t')
            stripped = line.strip()

            # Extract title and page number
            match = re.match(r'^(.*?)(?:\s+(\d+))?$', stripped)
            if not match:
                continue
            title = match.group(1).strip()
            page = int(match.group(2)) if match.group(2) else None

            structure.append((depth, title, page))
    return structure


def main():
    reader = PdfReader("ip.pdf")
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    # before book infos
    writer.add_outline_item(title='Cover', page_number=0)


    outline_stack = [None, None, None]  # [chapter, subchapter, subsubchapter]

    page_offset = 0
    structure = parse_structure("chaps.txt")

    chap_cnt = 0
    subchap_cnt = 0
    subsubchap_cnt = 0

    chap_exclusion = set([
        'Index'
    ])

    subchap_exclusion = set([
        'Notes',
        'Further Reading'
    ])

    for depth, title, page in structure:
        if page is None:
            continue

        # Adjust actual page number with offset
        pdf_page_number = page + page_offset

        # Create outline item and link to correct parent

        if depth == 0:
            # Chapter
            chap_cnt += 1
            subchap_cnt = 0
            subsubchap_cnt = 0
            #if not title.startswith('Appendix') and title not in chap_exclusion:
            #    title = f"Chapter {chap_cnt}: {title}"
            outline_stack[0] = writer.add_outline_item(title=title, page_number=pdf_page_number)
        elif depth == 1:
            # Subchapter
            subchap_cnt += 1
            subsubchap_cnt = 0
            """ if title not in subchap_exclusion:
                title = f"{chap_cnt}.{subchap_cnt} {title}" """
            outline_stack[1] = writer.add_outline_item(
                title=title,
                page_number=pdf_page_number,
                parent=outline_stack[0]
            )
        elif depth == 2:
            # Subsubchapter
            subsubchap_cnt += 1
            #title = f'{chap_cnt}.{subchap_cnt}.{subsubchap_cnt} {title}'
            writer.add_outline_item(
                title=title,
                page_number=pdf_page_number,
                parent=outline_stack[1]
            )

    # After book content
    #writer.add_outline_item(title='Index', page_number=)

    with open("op.pdf", "wb") as f:
        writer.write(f)


if __name__ == "__main__":
    main()
