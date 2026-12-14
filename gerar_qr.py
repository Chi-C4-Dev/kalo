# Gera o QR code do site em alta resolução, pronto para imprimir no cartão.
# Uso:  pip install "qrcode[pil]"
#       python gerar_qr.py https://chi-c4-dev.github.io/NOME-DO-REPO/
import sys
import qrcode
from qrcode.constants import ERROR_CORRECT_H

url = sys.argv[1] if len(sys.argv) > 1 else "https://chi-c4-dev.github.io/kalo/"

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=40, border=4)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#5c1a33", back_color="white")  # vinho escuro: lê-se bem e combina com o site
img.save("qrcode.png")
print(f"qrcode.png criado ({img.size[0]}px) -> {url}")
