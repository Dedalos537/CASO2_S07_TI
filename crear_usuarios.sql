-- ===============================================
-- Script SQL para crear usuarios en gestion_riesgos
-- Sistema de Gestión de Riesgos Informáticos
-- ===============================================

-- Seleccionar la base de datos
USE gestion_riesgos;

-- Verificar que las tablas existen
SHOW TABLES;

-- Ver estructura de la tabla usuarios
DESCRIBE usuarios;

-- Limpiar usuarios existentes si es necesario (descomenta si quieres borrar y recrear)
-- DELETE FROM usuarios WHERE username IN ('admin', 'usuario');

-- Insertar usuario administrador
INSERT INTO usuarios (username, email, password_hash, rol, is_active) 
VALUES ('admin', 'admin@riskmanager.com', 'pbkdf2:sha256:600000$ewJ1IBrTPdunimVs$c1e01d56779d94d0da7c066be0ede3bd73b3a6295f2f2bd9c9ed394bd5fdc5d4', 'admin', 1);

-- Insertar usuario regular
INSERT INTO usuarios (username, email, password_hash, rol, is_active) 
VALUES ('usuario', 'usuario@riskmanager.com', 'pbkdf2:sha256:600000$w5C2qSNENK6fjmCH$7188074e0d8ac698ce2cc00185a1acfba29b5c2b5baa21d37a9e1e4a4e225bad', 'usuario', 1);

-- Verificar que los usuarios se crearon correctamente
SELECT id, username, email, rol, is_active, created_at FROM usuarios;

-- ===============================================
-- CREDENCIALES PARA PROBAR LA APLICACIÓN:
-- 
-- Administrador:
--   Usuario: admin
--   Contraseña: admin123
--   Permisos: Ver todas las solicitudes, cambiar estados, agregar comentarios
--
-- Usuario Regular:
--   Usuario: usuario  
--   Contraseña: usuario123
--   Permisos: Crear solicitudes, editar sus propias solicitudes
-- ===============================================

-- Consultas adicionales útiles:

-- Ver todas las solicitudes con usuarios
SELECT sr.*, u.username 
FROM solicitudes_riesgo sr 
JOIN usuarios u ON sr.usuario_id = u.id 
ORDER BY sr.fecha_solicitud DESC;

-- Ver comentarios con usuarios
SELECT c.*, u.username, u.rol
FROM comentarios c 
JOIN usuarios u ON c.usuario_id = u.id 
ORDER BY c.fecha_comentario DESC;

-- Estadísticas básicas
SELECT 
    COUNT(*) as total_usuarios,
    SUM(CASE WHEN rol = 'admin' THEN 1 ELSE 0 END) as admins,
    SUM(CASE WHEN rol = 'usuario' THEN 1 ELSE 0 END) as usuarios_regulares
FROM usuarios;
