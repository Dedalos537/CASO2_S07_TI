# Sistema de Gestión de Riesgos Informáticos - Manual Completo

## 🚀 Descripción General

Sistema web desarrollado en Flask para la gestión de solicitudes de riesgos informáticos con autenticación segura, roles de usuario y diseño responsivo estilo GitHub.

## ✨ Características Principales

### 🔐 Autenticación y Seguridad
- **Contraseñas encriptadas** usando Werkzeug Security
- **Sistema de sesiones** con Flask-Login
- **Control de acceso** basado en roles (usuario/admin)
- **Protección de rutas** con decoradores de autenticación

### 👥 Sistema de Roles
- **Usuario Regular**: Puede crear y editar sus propias solicitudes
- **Administrador**: Puede ver todas las solicitudes, cambiar estados y agregar comentarios

### 📋 Gestión de Solicitudes
- **Estados**: Abierto, En Revisión, Cerrado
- **Prioridades**: Baja, Media, Alta, Crítica
- **Categorías**: Seguridad, Hardware, Software, Red, Datos, Otros
- **Sistema de comentarios** para feedback de administradores

### 🎨 Diseño y Experiencia de Usuario
- **Responsive Design** estilo GitHub
- **Sistema de colores** coherente con GitHub Primer
- **Iconos Bootstrap** para mejor experiencia visual
- **Navegación intuitiva** adaptada al rol del usuario

## 🏗️ Arquitectura del Sistema

### Estructura de Archivos
```
CASO2_S07_TI/
├── app.py                      # Aplicación principal Flask
├── database.py                 # Modelos de datos y conexión
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Documentación básica
├── static/
│   ├── css/                    # Hojas de estilo personalizadas
│   └── js/                     # Scripts JavaScript
└── templates/
    ├── base.html               # Template base con diseño GitHub
    ├── login.html              # Formulario de autenticación
    ├── dashboard.html          # Panel principal con estadísticas
    ├── solicitud_form.html     # Formulario para crear solicitudes
    ├── solicitud_detalle.html  # Vista detallada de solicitudes
    ├── solicitud_admin.html    # Panel de administración
    └── solicitudes_lista.html  # Lista completa de solicitudes
```

### Base de Datos MySQL
**Tablas principales:**
- `usuarios`: Almacena usuarios con contraseñas encriptadas y roles
- `solicitudes_riesgo`: Registro de todas las solicitudes de riesgo
- `comentarios`: Sistema de comentarios para feedback administrativo

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.8+
- MySQL Server
- pip (gestor de paquetes Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   cd CASO2_S07_TI
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   # .venv\Scripts\activate    # Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar MySQL**
   - Crear base de datos: `sistema_riesgos`
   - Usuario: `root`
   - Contraseña: `Rucula_530`

5. **Inicializar la aplicación**
   ```bash
   python database.py  # Crear tablas y usuario admin
   python app.py       # Iniciar servidor
   ```

6. **Acceder al sistema**
   - URL: `http://localhost:5001`
   - Admin: `admin` / `admin123`
   - Usuario de prueba: `usuario` / `usuario123`

## 👨‍💻 Guía de Usuario

### Para Usuarios Regulares

#### Crear Nueva Solicitud
1. Accede al dashboard
2. Haz clic en "Nueva Solicitud"
3. Completa el formulario:
   - **Título**: Descripción concisa del riesgo
   - **Categoría**: Selecciona la más apropiada
   - **Prioridad**: Evalúa la urgencia
   - **Descripción**: Detalla el problema completo
4. Envía la solicitud

#### Seguimiento de Solicitudes
- **Dashboard**: Vista general con estadísticas personales
- **Mis Solicitudes**: Lista detallada de tus solicitudes
- **Detalle**: Estado actual y comentarios de administradores

### Para Administradores

#### Panel de Administración
- **Vista completa** de todas las solicitudes
- **Filtros avanzados** por estado, prioridad y categoría
- **Estadísticas globales** del sistema

#### Gestión de Solicitudes
1. Accede a cualquier solicitud
2. **Cambiar estado**:
   - Abierto → En Revisión → Cerrado
3. **Agregar comentarios**:
   - Feedback para el usuario
   - Instrucciones adicionales
   - Resoluciones implementadas

## 🔧 Características Técnicas

### Seguridad Implementada
- **Hash de contraseñas** con salt aleatorio
- **Sanitización de inputs** automática
- **Validación del lado del servidor**
- **Protección CSRF** integrada

### Performance y Escalabilidad
- **Connection pooling** para MySQL
- **Consultas optimizadas** con índices
- **Carga lazy** de comentarios
- **Templates cacheable**

### Responsive Design
- **Mobile-first approach**
- **Breakpoints** adaptativos
- **Sistema de grid** flexible
- **Componentes reutilizables**

## 🎨 Sistema de Diseño GitHub

### Colores Principales
- **Primary**: `#0969da` (azul GitHub)
- **Success**: `#1a7f37` (verde)
- **Warning**: `#d1242f` (rojo)
- **Muted**: `#656d76` (gris)

### Componentes Reutilizables
- **GitHub Cards**: Contenedores principales
- **Labels**: Badges de estado y prioridad
- **Buttons**: Estilo GitHub con variantes
- **Forms**: Controls con validación visual

## 📊 Monitoreo y Logs

### Información Registrada
- **Accesos de usuario** con timestamps
- **Cambios de estado** en solicitudes
- **Errores de autenticación**
- **Actividad administrativa**

### Métricas Disponibles
- Solicitudes por categoría
- Distribución de prioridades
- Tiempo de resolución promedio
- Actividad de usuarios

## 🔧 Configuración Avanzada

### Variables de Entorno (Opcional)
```bash
export FLASK_ENV=development
export FLASK_DEBUG=1
export DATABASE_URL=mysql://root:Rucula_530@localhost/sistema_riesgos
```

### Personalización de Temas
Modifica las variables CSS en `templates/base.html`:
```css
:root {
  --color-canvas-default: #ffffff;
  --color-canvas-subtle: #f6f8fa;
  --color-btn-primary-bg: #0969da;
}
```

## 🚀 Deployment en Producción

### Preparación
1. **Configurar WSGI server** (Gunicorn)
2. **Proxy reverso** con Nginx
3. **SSL/TLS** para HTTPS
4. **Base de datos** optimizada

### Comandos de Producción
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 🔮 Futuras Mejoras

### Funcionalidades Planificadas
- **Notificaciones email** automáticas
- **Dashboard avanzado** con gráficos
- **API REST** para integración
- **Sistema de archivos adjuntos**
- **Workflow personalizable**

### Optimizaciones Técnicas
- **Redis** para caché
- **Elasticsearch** para búsquedas
- **Docker** containerization
- **CI/CD** pipeline

## 📞 Soporte y Contacto

Para soporte técnico o consultas sobre el sistema:
- **Documentación**: Este archivo y README.md
- **Logs**: Revisar output de la aplicación Flask
- **Base de datos**: Verificar conexión MySQL

---

## 🎯 Resumen de Funcionalidades Implementadas

✅ **Autenticación segura** con contraseñas encriptadas  
✅ **Sistema de roles** (usuario/admin)  
✅ **CRUD completo** de solicitudes de riesgo  
✅ **Sistema de comentarios** para feedback  
✅ **Diseño responsive** estilo GitHub  
✅ **Dashboard** con estadísticas  
✅ **Filtros avanzados** de búsqueda  
✅ **Validación de formularios**  
✅ **Gestión de estados** de solicitudes  
✅ **Panel administrativo** completo  

**¡El sistema está completamente funcional y listo para usar!** 🚀
