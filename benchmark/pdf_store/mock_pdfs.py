# !/usr/bin/python

# Based of: https://stackoverflow.com/questions/2252726/how-to-create-pdf-files-in-python

from reportlab.pdfgen import canvas
from reportlab.lib.units import inch, cm

# Edit sample accordingly.
if __name__ == '__main__':
    c_pdf = canvas.Canvas('sample.pdf')
    c_pdf.drawImage('sample.jpg', 0, 0, 10*cm, 10*cm)

    c_pdf.showPage()
    c_pdf.showPage()
    c_pdf.showPage()

    c.save()


# EOF

