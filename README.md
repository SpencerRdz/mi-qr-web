# mi-qr-web

Este proyecto es una aplicación web que permite a los usuarios generar códigos QR a partir de cualquier URL que ingresen. Utiliza Flask como framework web y la biblioteca `qrcode` para la generación de códigos QR.

## Estructura del Proyecto

El proyecto tiene la siguiente estructura de archivos:

```
mi-qr-web
├── app.py                # Punto de entrada de la aplicación web
├── qr.py                 # Lógica para generar códigos QR
├── requirements.txt      # Dependencias necesarias
├── templates             # Plantillas HTML
│   ├── index.html        # Formulario para ingresar la URL
│   └── resultado.html     # Muestra el código QR generado
├── static                # Archivos estáticos (CSS y JS)
│   ├── css
│   │   └── styles.css    # Estilos para la interfaz de usuario
│   └── js
│       └── main.js       # Scripts para mejorar la interactividad
├── .env                  # Variables de entorno
└── README.md             # Documentación del proyecto
```

## Instalación

1. Clona el repositorio en tu máquina local.
2. Navega al directorio del proyecto.
3. Crea un entorno virtual y actívalo:
   ```
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   venv\Scripts\activate     # En Windows
   ```
4. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta la aplicación:
   ```
   python app.py
   ```
2. Abre tu navegador y ve a `http://127.0.0.1:5000`.
3. Ingresa la URL que deseas convertir en un código QR y haz clic en el botón para generar el código.
4. Después de generar el código QR, podrás descargarlo desde la página de resultados.

## Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar el proyecto, por favor abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.