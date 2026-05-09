import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

base = Path('.').resolve()
print('BASE', base)
print('FILES', sorted([p.name for p in base.iterdir()]))

ns = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    's': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
}


def extract_docx_text(path):
    with zipfile.ZipFile(path, 'r') as z:
        if 'word/document.xml' not in z.namelist():
            return ''
        xml = z.read('word/document.xml')
    root = ET.fromstring(xml)
    paragraphs = []
    for p in root.findall('.//w:p', ns):
        texts = [t.text for t in p.findall('.//w:t', ns) if t.text]
        if texts:
            paragraphs.append(''.join(texts))
    return '\n'.join(paragraphs)


def extract_pptx_text(path):
    with zipfile.ZipFile(path, 'r') as z:
        slides = [n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')]
        slides.sort()
        text_slides = []
        for slide_name in slides:
            xml = z.read(slide_name)
            root = ET.fromstring(xml)
            texts = [t.text for t in root.findall('.//a:t', ns) if t.text]
            text_slides.append(' '.join(texts))
    return text_slides


def extract_xlsx_preview(path):
    with zipfile.ZipFile(path, 'r') as z:
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            xml = z.read('xl/sharedStrings.xml')
            root = ET.fromstring(xml)
            for si in root.findall('.//s:si', ns):
                texts = [t.text for t in si.findall('.//s:t', ns) if t.text]
                shared_strings.append(''.join(texts))
        sheets = []
        if 'xl/workbook.xml' in z.namelist():
            wbxml = ET.fromstring(z.read('xl/workbook.xml'))
            for sheet in wbxml.findall('.//s:sheet', ns):
                sheets.append(sheet.attrib.get('name'))
        preview = []
        for idx, sheet in enumerate(sheets, start=1):
            path_name = f'xl/worksheets/sheet{idx}.xml'
            if path_name not in z.namelist():
                continue
            xml = z.read(path_name)
            root = ET.fromstring(xml)
            rows = []
            for row in root.findall('.//s:row', ns)[:5]:
                values = []
                for c in row.findall('s:c', ns):
                    value = c.find('s:v', ns)
                    if value is None or value.text is None:
                        values.append('')
                    elif c.attrib.get('t') == 's':
                        idx = int(value.text)
                        values.append(shared_strings[idx] if idx < len(shared_strings) else '')
                    else:
                        values.append(value.text)
                rows.append(values)
            preview.append((sheet, rows))
    return preview


for p in sorted(base.iterdir()):
    if p.suffix.lower() in ['.docx', '.docm', '.dotx', '.dotm']:
        print('DOCX', p.name)
        try:
            text = extract_docx_text(p)
            print(text[:1600].replace('\n', '\\n'))
        except Exception as e:
            print('DOCX ERR', p.name, type(e).__name__, e)
    elif p.suffix.lower() in ['.pptx', '.pptm']:
        print('PPTX', p.name)
        try:
            slides = extract_pptx_text(p)
            for i, slide_text in enumerate(slides[:8], 1):
                print(f'SLIDE {i}:', slide_text[:1200].replace('\n', '\\n'))
        except Exception as e:
            print('PPTX ERR', p.name, type(e).__name__, e)
    elif p.suffix.lower() == '.xlsx':
        print('XLSX', p.name)
        try:
            preview = extract_xlsx_preview(p)
            for sheet_name, rows in preview:
                print('SHEET', sheet_name, rows)
        except Exception as e:
            print('XLSX ERR', p.name, type(e).__name__, e)
