# Formulario con Guardado Automático

Este programa es una aplicación de escritorio desarrollada en Python usando la biblioteca `tkinter`. Permite al usuario llenar un formulario con los siguientes campos:

- Nombre
- Correo
- Edad
- Comentarios

## Características principales

- **Guardado automático:** El estado del formulario se guarda automáticamente en el archivo `formulario.json` cada vez que el usuario sale de un campo (evento de pérdida de foco).
- **Recuperación de estado:** Al abrir la aplicación, los datos previamente guardados se cargan automáticamente en los campos del formulario.
- **Envío y limpieza:** Al presionar el botón "Enviar", el formulario muestra un mensaje de éxito, borra el archivo de estado y limpia todos los campos.

## Uso

1. Ejecuta `main.py` para abrir la ventana del formulario.
2. Completa los campos. Puedes cerrar y volver a abrir la aplicación sin perder los datos ingresados.
3. Al presionar "Enviar", los datos se eliminan y el formulario se reinicia.

## Requisitos

- Python 3.x
- Biblioteca estándar `tkinter` (incluida en la mayoría de instalaciones de Python)

## Archivos

- `main.py`: Código fuente principal de la aplicación.
- `formulario.json`: Archivo donde se guarda el estado del formulario.

---

Este programa es útil para formularios donde se desea evitar la pérdida de datos por cierre accidental o interrupciones, asegurando que la información se conserve hasta su envío.
