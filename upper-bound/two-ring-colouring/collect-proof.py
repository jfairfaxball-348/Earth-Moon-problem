"""Optional PDF packet. Requires pdflatex and pypdf 6."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from pypdf import PdfWriter

root = Path(__file__).resolve().parent
parts = [('B. Minimum order for twelve', 'twelve', 10),
         ('A. Eleven colours through order 99', 'through-99', 12),
         ('C. Excluding order 100', 'through-100', 6),
         ('Cuts in two triangulations and order 101', 'critical-cuts', 14),
         ('Nonspanning identifications and orders 102 and 103', 'nonspanning', 16),
         ('Deficit and eleven colours through order 105', 'deficit', 27)]
writer = PdfWriter()
with TemporaryDirectory() as tmp:
    run(['pdflatex', '-halt-on-error', '-interaction=batchmode',
         '-output-directory='+tmp, 'proof-guide.tex'], cwd=root, check=True)
    writer.append(str(Path(tmp)/'proof-guide.pdf'), outline_item='Guide to the proof')
    assert len(writer.pages) == 1
    for title, directory, count in parts:
        previous = len(writer.pages)
        writer.append(str(root/directory/'report.pdf'), outline_item=title,
                      import_outline=False)
        assert len(writer.pages) == previous+count
    writer.add_metadata({'/Title': 'Earth–Moon • Eleven colours through order 105',
                         '/Subject': 'Research draft for independent review'})
    writer.write('earth-moon-proof.pdf')
