from markitdown import MarkItDown
from pathlib import Path

pdf_path = r"C:\Users\HP OMEN\Documents\SoftWare\markitdown-main\docs\POLÍTICA DESARROLLO SEGURO, PROCEDIMIENTO SDLC SEGURO.docx"

md = MarkItDown()

result = md.convert(pdf_path)

output_file = Path("Correccion3.md")

output_file.write_text(
    result.text_content,
    encoding="utf-8"
)

print(f"Archivo generado: {output_file.absolute()}")



