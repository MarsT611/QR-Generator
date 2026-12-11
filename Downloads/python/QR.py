import qrcode

url = input("Ingresa el URL: ").strip()
file_path = "C:\\Users\\usera\\OneDrive\\Desktop\\qr\\QR.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print("TU CODIGO QR FUE CREADO")
