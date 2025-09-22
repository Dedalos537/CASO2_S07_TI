# Sistema de Gestión de Riesgos Informáticos

Un sistema web desarrollado en Flask para la gestión de solicitudes de riesgos informáticos con autenticación segura y encriptación de contraseñas.

## Características

- **Autenticación Segura**: Sistema de login con contraseñas encriptadas usando Werkzeug
- **Gestión de Riesgos**: Formularios para crear, leer, actualizar y eliminar solicitudes de riesgos
- **Interfaz Moderna**: Bootstrap 5 para un diseño responsive y atractivo
- **Base de Datos MySQL**: Almacenamiento robusto con PyMySQL
- **Dashboard**: Panel de control con estadísticas y vista general
- **Filtros Avanzados**: Sistema de filtrado por estado, prioridad y categoría

## Requisitos del Sistema

- Python 3.9+
- MySQL Server
- Navegador web moderno

## Configuración de MySQL

Asegúrate de tener MySQL instalado y configurado con:
- Usuario: `root`
- Contraseña: `Rucula_530`
- Servidor: `localhost`

## Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd CASO2_S07_TI
   ```

2. **Activar el entorno virtual** (ya configurado)
   ```bash
   source .venv/bin/activate  # En macOS/Linux
   # o
   .venv\Scripts\activate     # En Windows
   ```

3. **Instalar dependencias** (ya instaladas)
   ```bash
   pip install -r requirements.txt
   ```

4. **Inicializar la base de datos** (ya ejecutado)
   ```bash
   python database.py
   ```

5. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```

## Uso del Sistema

### Acceso al Sistema

1. Abrir navegador en: `http://localhost:5001`
2. Usar las credenciales de prueba:
   - **Administrador**: `admin` / `admin123`
   - **Usuario**: `usuario` / `usuario123`

### Funcionalidades

#### Dashboard
- Vista general del sistema
- Estadísticas de solicitudes
- Solicitudes recientes
- Accesos rápidos

#### Gestión de Solicitudes
- **Crear**: Nueva solicitud de riesgo con formulario detallado
- **Listar**: Ver todas las solicitudes con filtros
- **Ver**: Detalles completos de una solicitud
- **Editar**: Modificar solicitudes existentes
- **Eliminar**: Eliminar solicitudes con confirmación

#### Categorías de Riesgo
- Seguridad
- Hardware
- Software
- Red
- Datos
- Otros

#### Niveles de Prioridad
- Baja
- Media
- Alta
- Crítica

#### Estados de Solicitud
- Pendiente
- En Proceso
- Resuelto
- Cerrado

## Estructura del Proyecto

```
CASO2_S07_TI/
│
├── app.py                 # Aplicación principal Flask
├── database.py            # Configuración y modelos de BD
├── requirements.txt       # Dependencias del proyecto
│
├── templates/             # Plantillas HTML
│   ├── base.html         # Plantilla base con Bootstrap
│   ├── login.html        # Página de inicio de sesión
│   ├── dashboard.html    # Panel principal
│   ├── solicitud_form.html    # Formulario crear/editar
│   ├── solicitudes_lista.html # Lista de solicitudes
│   └── solicitud_detalle.html # Detalles de solicitud
│
└── static/               # Archivos estáticos
    ├── css/              # Estilos personalizados
    └── js/               # JavaScript personalizado
```

## Seguridad Implementada

### Encriptación de Contraseñas
- Uso de `Werkzeug.security` para hash seguro
- Salt automático para cada contraseña
- Verificación segura en el login

### Autenticación
- Flask-Login para gestión de sesiones
- Protección de rutas con `@login_required`
- Sesiones seguras con clave secreta

### Base de Datos
- Conexiones parametrizadas para prevenir SQL injection
- Validación de datos de entrada
- Manejo de errores robusto

## Tecnologías Utilizadas

- **Backend**: Flask 2.3.3
- **Autenticación**: Flask-Login 0.6.3
- **Base de Datos**: MySQL con PyMySQL 1.1.0
- **Seguridad**: Werkzeug 2.3.7, Cryptography 41.0.4
- **Frontend**: Bootstrap 5.3.0, Bootstrap Icons
- **Estilos**: CSS personalizado con gradientes

## API/Rutas Principales

- `GET /` - Página principal (redirección)
- `GET,POST /login` - Inicio de sesión
- `GET /logout` - Cerrar sesión
- `GET /dashboard` - Panel principal
- `GET,POST /nueva-solicitud` - Crear solicitud
- `GET /solicitudes` - Listar solicitudes con filtros
- `GET /solicitud/<id>` - Ver detalles
- `GET,POST /solicitud/<id>/editar` - Editar solicitud
- `POST /solicitud/<id>/eliminar` - Eliminar solicitud

## Características de la Base de Datos

### Tabla `usuarios`
- ID autoincremental
- Username único
- Email único
- Password hasheado
- Timestamps de creación
- Estado activo/inactivo

### Tabla `solicitudes_riesgo`
- ID autoincremental
- Usuario ID (clave foránea)
- Título, descripción detallada
- Categoría y prioridad
- Estado de la solicitud
- Timestamps de creación y actualización
- Notas adicionales

## Mantenimiento

### Logs
- Configuración de logging en `app.py`
- Errores registrados para debugging
- Información de conexiones de BD

### Respaldos
- Recomendado hacer respaldos regulares de MySQL
- Estructura de BD fácil de exportar/importar

## Soporte

Para problemas o dudas sobre el sistema:
1. Revisar los logs de la aplicación
2. Verificar conexión a MySQL
3. Comprobar que todas las dependencias están instaladas
4. Asegurar que el puerto 5001 esté disponible

## Licencia

Este es un proyecto educativo para demostración de conceptos de desarrollo web seguro.
