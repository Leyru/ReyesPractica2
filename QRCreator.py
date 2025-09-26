import qrcode as Jonax
Titulos = "Este es el nombre del archivo.png"
img = Jonax.make('Este es un QR que dice algo.')
type(img)

img.save(Titulos)