# 📌 Next-Gen CRUD - Gestor de Tareas con Flask

## 📖 Descripción del proyecto

Este proyecto es una aplicación web tipo CRUD (Create, Read, Update, Delete) desarrollada con Python y Flask.

Permite gestionar tareas con funcionalidades como:
- Crear tareas
- Listar tareas
- Editar tareas
- Eliminar tareas
- Filtrar tareas por estado
- Buscar tareas por nombre
- Visualizar fecha y hora de creación
- Ver contador de tareas (total, pendientes y completadas)

El objetivo del proyecto es aprender el uso de un framework diferente a los vistos en clase, aplicando buenas prácticas de desarrollo web y uso de base de datos.

---

## ⚙️ Tecnologías utilizadas

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML5
- Bootstrap 5

---

## 📁 Estructura del proyecto

CRUDPython/
│
├── app.py
├── database.py
├── requirements.txt
│
├── models/
│   └── tarea.py
│
├── templates/
│   ├── index.html
│   ├── crear.html
│   └── editar.html
│
└── tareas.db

---

## 🚀 Instalación y ejecución

Sigue estos pasos para ejecutar el proyecto en local:

### 1. Clonar el repositorio

```bash
git clone https://github.com/tuusuario/tu-repositorio.git
cd tu-repositorio

### 2. Crear entorno virtual
python -m venv venv

### 3. Activar entorno virtual

venv\Scripts\activate

### 4. Instalar dependencias
pip install -r requirements.txt

### 5. Ejecutar el proyecto
python app.py

Luego abrir en el navegador:

http://127.0.0.1:5000

📊 Funcionalidades principales

✔ CRUD completo
Crear tareas
Ver tareas
Editar tareas
Eliminar tareas

✔ Filtros y búsqueda
Filtrar por estado (Pendiente / Completada)
Buscar tareas por título

✔ Información adicional
Fecha de creación automática
Hora de creación automática
Contadores de tareas:
    Total
    Pendientes
    Completadas

🤖Uso de Inteligencia Artificial

Durante el desarrollo del proyecto se ha utilizado un asistente de inteligencia artificial como apoyo técnico para:

Resolver errores de configuración en Flask
Aprender a estructurar un proyecto CRUD
Mejorar la conexión con la base de datos SQLite
Optimizar consultas con SQLAlchemy
Apoyar en la creación de vistas HTML con Bootstrap

La IA ha sido utilizada como herramienta de aprendizaje y soporte, simulando un entorno de desarrollo profesional.

🧠 Aprendizajes

Con este proyecto se ha aprendido a:

Crear aplicaciones web con Flask
Gestionar bases de datos con SQLAlchemy
Implementar operaciones CRUD completas
Estructurar un proyecto backend
Integrar frontend con Bootstrap
Trabajar con filtros, búsquedas y contadores