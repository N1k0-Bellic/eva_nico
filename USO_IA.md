Nicolás Diaz -----------------------------------------------------------------------------

Herramienta utilizada:
GitHub Copilot (como apoyo y copiloto en Visual Studio Code) y Gemini (como asistente técnico).

Para qué se utilizó:
Lo usé como guía de consulta rápida para verificar sintaxis de Django y Django REST Framework, resolver dudas puntuales de configuración, agilizar la escritura del código base y revisar el despliegue.

Evaluación 3 — Partes del proyecto donde se utilizó:
- Configuración inicial del proyecto, ajustes de idioma, zona horaria y multimedia en settings.py.
- Creación de los modelos (Categoria, Juego con sus campos y Pedido) y sus relaciones en models.py.
- Personalización del panel de administración (admin.py), incluyendo el formateo de precios a pesos chilenos, filtros y listados.

Evaluación 4 — Partes del proyecto donde se utilizó:
- Registro de cuentas con correo único, inicio/cierre de sesión, menú según sesión y redirecciones de autenticación.
- Exigencia de sesión para pedir, asociación del pedido a la cuenta, vista Mis pedidos y protección de comprobantes.
- Instalación de Django REST Framework y creación de la API pública de categorías y juegos con búsqueda y filtro por categoría.


Andru Colque ------------------------------------------------------------------------------

Herramienta utilizada:
ChatGPT y asistentes de IA (como apoyo durante el proyecto).

Para qué se utilizó:
Lo utilicé como guía de consultas para resolver dudas sobre Django, Django REST Framework y JWT, solucionar errores, implementar funcionalidades de la API de pedidos y preparar la documentación y el despliegue.

Evaluación 3 — Partes del proyecto donde se utilizó:
- Creación del catálogo de juegos, búsqueda por nombre y filtro por categorías en views.py.
- Creación del formulario de pedidos y sus validaciones.
- Desarrollo de plantillas HTML para mostrar el catálogo, detalles de cada juego y comprobante de compra.
- Resolución de errores relacionados con las vistas, rutas y plantillas.

Evaluación 4 — Partes del proyecto donde se utilizó:
- Configuración de Simple JWT (duración de 30 minutos y rutas de token) y endpoint autenticado con JWT para crear y listar pedidos propios.
- Consulta y cancelación de pedidos propios devolviendo el stock, paginación por defecto en la API REST y filtro de búsqueda en pedidos propios por código o juego.
- Datos de prueba, ajustes de configuración/despliegue en Render y redacción de la documentación final (README.md y USO_IA.md).
