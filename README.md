# Tablero de Retos IA

Proyecto ejemplo: backend en Flask + PostgreSQL y frontend estático (HTML/CSS/JS) que consume la API mediante fetch.

## Estructura
- backend/: aplicación Flask
- frontend/: archivos estáticos (HTML/CSS/JS)

## Instrucciones rápidas
1. Copia `backend/.env.example` a `backend/.env` y edita con tus credenciales reales de PostgreSQL.
2. Crear y activar un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows
   ```
3. Instalar dependencias:
   ```bash
   pip install -r backend/requirements.txt
   ```
4. Iniciar PostgreSQL y crear la base de datos indicada en `.env` (o usar docker-compose si prefieres).
5. Ejecutar la app:
   ```bash
   cd backend
   flask run
   ```
6. Abrir `frontend/index.html` en tu navegador (o servirlo con un servidor estático).

## Nota de seguridad
El archivo `.env.example` solo es un ejemplo. **No** subas credenciales reales a repositorios públicos.
