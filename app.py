import sys

import pyqrcode
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

qrcode = None


def qrGui():
    global qrcode
    text = entry.text()
    if not text:
        label.setText("Escribe algo...")
        return

    qrcode = pyqrcode.create(text)
    qrcode.png("qr.png", scale=6)

    pix = QPixmap("qr.png")
    label.setPixmap(pix)


def qrBrowser():
    if qrcode:
        qrcode.show()


app = QApplication(sys.argv)

win = QWidget()
win.resize(400, 400)
win.setWindowTitle("App QRCode")

layout = QVBoxLayout(win)

entry = QLineEdit()
btn = QPushButton("Generar QR")
label = QLabel()
text = QLabel(
    "Escribe aqui lo que quieres que se muestre al escanear el código QR, ej: celular, email, etc."
)

btn.clicked.connect(qrGui)
btn_web = QPushButton("Abrir en navegador")
btn_web.clicked.connect(qrBrowser)

layout.addWidget(text)
layout.addWidget(entry)
# fila 2 (dos botones juntos)
row_btns = QHBoxLayout()
row_btns.addWidget(btn)
row_btns.addWidget(btn_web)
layout.addLayout(row_btns)

# fila 3
layout.addWidget(label)

win.show()
app.exec()
