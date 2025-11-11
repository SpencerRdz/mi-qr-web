import qrcode

def generate_qr(url):
    qr = qrcode.make(url)
    qr_path = "static/mi_codigo_qr.png"
    qr.save(qr_path)
    return qr_path