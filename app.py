from flask import Flask, render_template, request, send_file
import qrcode
import os
from urllib.parse import urlparse

app = Flask(__name__)

def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        
        if not url:
            return render_template('index.html', error='Por favor ingresa una URL.')
        
        if not is_valid_url(url):
            return render_template('index.html', error='Por favor ingresa una URL válida.')
        
        try:
            qr = qrcode.make(url)
            qr_path = 'static/mi_codigo_qr.png'
            qr.save(qr_path)
            return render_template('resultado.html', qr_path=qr_path, url=url)
        except Exception as e:
            return render_template('index.html', error=f'Error al generar QR: {str(e)}')
    
    return render_template('index.html')

@app.route('/download')
def download():
    return send_file('static/mi_codigo_qr.png', as_attachment=True, download_name='codigo_qr.png')

if __name__ == '__main__':
    app.run(debug=True)