import qrcode

def generate_qr(medID, filename="qr.png"):
    img = qrcode.make(medID)
    img.save(filename)
    return filename
