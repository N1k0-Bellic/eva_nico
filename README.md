# Tienda de Juegos de Mesa — Evaluación 4

Aplicación web y API REST desarrollada con Django y Django REST Framework para gestionar un catálogo de juegos de mesa, autenticación de usuarios, carrito/pedidos y consulta de órdenes.

## Información general
- URL pública (HTTPS): https://eva-nico.onrender.com
- Repositorio: https://github.com/N1k0-Bellic/eva_nico
- Integrantes: Nicolas Diaz, Andru Colque

## Ejecución en local

1. Clonar el repositorio y entrar a la carpeta del proyecto:
git clone https://github.com/N1k0-Bellic/eva_nico.git
cd eva_nico

2. Crear y activar un entorno virtual e instalar dependencias:
python -m venv .venv
# En Windows (PowerShell):
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

3. Aplicar migraciones y levantar el servidor local:
python manage.py migrate
python manage.py runserver


## Usuarios de prueba
Todos los usuarios de prueba utilizan la contraseña: Inacap.2026

- admin
  - Rol: Administrador / Staff
  - Pedidos de prueba: 4 pedidos registrados
- bodega
  - Rol: Encargado de bodega (Grupo Bodega)
  - Pedidos de prueba: Sin pedidos
- cliente1
  - Nombre: cliente
  - Apellido: uno
  - Correo: cliente1@gmail.com
  - Teléfono: 944556677
  - Rol: Cliente
  - Pedidos de prueba: 2 pedidos (C0EBE3EB - Risk, E53FF07F - Monopoly)
- cliente2
  - Nombre: cliente
  - Apellido: dos
  - Correo: cliente2@gmail.com
  - Teléfono: 922334455
  - Rol: Cliente
  - Pedidos de prueba: 2 pedidos (4C535CB6 - Exploding Kittens, 27DAA4CD8 - Catan)


## Endpoints de la API
Reemplaza https://eva-nico.onrender.com por http://127.0.0.1:8000 si pruebas en local:

- POST /api/token/
  - Requiere token: No (entrega tokens access y refresh)
  - Ejemplo (curl):
    curl -X POST https://eva-nico.onrender.com/api/token/ -H "Content-Type: application/json" -d "{\"username\":\"cliente1\",\"password\":\"Inacap.2026\"}"

- POST /api/token/refresh/
  - Requiere token: No (envía el refresh token)
  - Ejemplo (curl):
    curl -X POST https://eva-nico.onrender.com/api/token/refresh/ -H "Content-Type: application/json" -d "{\"refresh\":\"TU_REFRESH_TOKEN\"}"

- GET /api/
  - Requiere token: Según permisos de la vista (usa Authorization: Bearer <access_token> si el endpoint es privado)
  - Ejemplo (curl):
    curl -H "Authorization: Bearer TU_ACCESS_TOKEN" https://eva-nico.onrender.com/api/
