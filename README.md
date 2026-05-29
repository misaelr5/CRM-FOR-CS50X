# CRM FOR CS50X

CRM FOR CS50X es una aplicación web hecha con Python, Flask y SQLite para gestionar clientes, proyectos, tareas, pagos, notas e importaciones de leads desde archivos CSV o JSON.

Su función principal es centralizar el seguimiento comercial y operativo de un pequeño negocio: registrar clientes, crear proyectos, controlar estados, cargar tareas pendientes y revisar métricas desde un panel simple.

Este proyecto fue realizado como tarea final para Harvard CS50x, aplicando conceptos de backend, base de datos, autenticación, templates HTML, CSS, JavaScript y organización de código.

## Cómo ejecutarlo

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
flask --app app init-db
flask --app app run
```

Luego abrir:

```text
http://127.0.0.1:5000
```
