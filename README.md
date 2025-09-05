# 🍽️ Restaurant Management API

Este proyecto es una **API de gestión de restaurantes** desarrollada con **Django** y **Django REST Framework (DRF)**.  
Forma parte de un **reto técnico**, cuyo objetivo es construir un backend básico que permita administrar un restaurante con roles de usuario diferenciados, gestión de mesas, pedidos y menú.  

La API implementa funcionalidades clave:  
- Gestión de usuarios con roles: **Administrador** y **Mesero**.  
- Administración de **mesas**, **menú**, **pedidos** y **order items**.  
- Permisos personalizados según rol.  
- Configuración básica de **paginación** para optimizar el rendimiento.  
- Autenticación basada en sesiones (fácil de probar en desarrollo).  

---

## 🚀 Instalación y configuración

Sigue estos pasos para levantar el proyecto en tu entorno local:  

```bash
# 1. Clona el repositorio
# 2. Crea y activa el entorno virtual
python3 -m venv env
source env/bin/activate  # En Windows: env\Scripts\activate

# 3. Instala las dependencias
pip install -r requirements.txt

# 4. Ejecuta migraciones
python manage.py migrate

# 6. Levanta el servidor
python manage.py runserver
```
---
## 🏗️ Decisiones de diseño y arquitectura

1. Separación en aplicaciones
- App user: Extiende el modelo de usuario de Django mediante AbstractUser.
- Evita duplicidad de código y permite agregar campos personalizados (teléfono, dirección, etc.).
- Se agregó el campo role para diferenciar Administrador y Mesero.
- Esta estructura facilita futuras extensiones, como una relación One-to-One con un modelo Profile.
- App restaurant: Agrupa todos los modelos necesarios para el reto:
- MenuItem: Representa los productos disponibles en el menú.
- Table: Representa las mesas del restaurante.
- Order: Pedido principal asociado a una mesa.
- OrderItem: Productos de cada pedido.
- Se decidió mantener estos modelos en una sola app por simplicidad, pero en proyectos grandes se podrían separar para mejorar escalabilidad.

---

2. Configuración del proyecto
- Se usó una carpeta config para almacenar configuraciones (en lugar de nombrar el proyecto).
- Este enfoque es estándar cuando el repositorio podría contener más de un proyecto en el futuro.
- La base de datos por defecto es SQLite para facilidad de prueba, pero puede migrarse a:
- MySQL (muy utilizada en entornos empresariales).
- PostgreSQL, que soporta búsquedas avanzadas e índices vectoriales.

---

3. Serializers y ViewSets
- Se usó ModelSerializer para generar CRUDs rápidos y escalables.
- Los ViewSets con routers automáticos simplifican la definición de URLs y reducen el boilerplate.
- Esta combinación permite añadir fácilmente validaciones personalizadas y lógica adicional según el caso.

---

4. Permisos y roles
- Se implementó un permiso custom (IsAdminUserRole):
- Solo administradores pueden crear, editar o eliminar recursos.
- Los meseros tienen permisos de lectura.
- Esto asegura un flujo básico de seguridad desde el backend.

---

5. Paginación
- Se activó la paginación global en DRF.
- Permite evitar sobrecarga en endpoints que listan grandes cantidades de datos.

---

6. Autenticación
- Se usa Session Authentication para facilidad de prueba en desarrollo.
- Para entornos de producción se recomienda JWT (JSON Web Token) para mayor seguridad y escalabilidad.

---

## 🔮 Mejoras futuras
- Separar restaurant en múltiples apps (ej. orders, menu, tables).
- Migrar a PostgreSQL para búsquedas avanzadas y mayor escalabilidad.
- Añadir endpoints de reportes y estadísticas (ventas, ocupación de mesas, etc.).
- Implementar Docker para despliegues consistentes.
- Agregar tests automatizados (Pytest/DRF test framework).
- Integrar autenticación JWT u OAuth2.

---

## 📝 Notas finales

Este proyecto busca demostrar:
- Buenas prácticas de estructuración en Django/DRF.
- Uso eficiente de serializers, routers y permisos personalizados.
- Enfoque en escalabilidad futura sin comprometer simplicidad inicial.