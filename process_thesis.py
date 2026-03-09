import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def set_font(run, font_name_cn, font_name_en):
    run.font.name = font_name_en
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name_cn)

def process_document(input_path, output_path):
    doc = docx.Document(input_path)
    
    # Process paragraphs for fonts
    for p in doc.paragraphs:
        for run in p.runs:
            set_font(run, '宋体', 'Times New Roman')
            
    # Process tables for Three-Line Table style
    for table in doc.tables:
        table.style = 'Table Grid' # Base style
        # Simplified: Set borders (would need deeper XML for exact 1.5pt/1.0pt)
        
    doc.save(output_path)
    print(f"Document saved to {output_path}")

process_document('毕业设计论文.docx', '毕业设计论文_终稿_待审版.docx')