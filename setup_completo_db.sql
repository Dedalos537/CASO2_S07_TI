-- ===============================================
-- Script completo para crear la base de datos gestion_riesgos
-- Sistema de Gestión de Riesgos Informáticos
-- ===============================================

-- Crear la base de datos si no existe
CREATE DATABASE IF NOT EXISTS gestion_riesgos;
USE gestion_riesgos;

-- ===============================================
-- TABLA: usuarios
-- ===============================================
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    rol ENUM('usuario', 'admin') DEFAULT 'usuario',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    INDEX idx_username (username),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ===============================================
-- TABLA: solicitudes_riesgo
-- ===============================================
CREATE TABLE IF NOT EXISTS solicitudes_riesgo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    titulo VARCHAR(200) NOT NULL,
    descripcion TEXT NOT NULL,
    categoria ENUM('Seguridad', 'Hardware', 'Software', 'Red', 'Datos', 'Otros') NOT NULL,
    prioridad ENUM('Baja', 'Media', 'Alta', 'Crítica') DEFAULT 'Media',
    estado ENUM('Abierto', 'En Revisión', 'Cerrado') DEFAULT 'Abierto',
    fecha_solicitud TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    INDEX idx_usuario_id (usuario_id),
    INDEX idx_estado (estado),
    INDEX idx_prioridad (prioridad),
    INDEX idx_categoria (categoria),
    INDEX idx_fecha_solicitud (fecha_solicitud)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ===============================================
-- TABLA: comentarios
-- ===============================================
CREATE TABLE IF NOT EXISTS comentarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    solicitud_id INT NOT NULL,
    usuario_id INT NOT NULL,
    comentario TEXT NOT NULL,
    fecha_comentario TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (solicitud_id) REFERENCES solicitudes_riesgo(id) ON DELETE CASCADE,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    INDEX idx_solicitud_id (solicitud_id),
    INDEX idx_usuario_id (usuario_id),
    INDEX idx_fecha_comentario (fecha_comentario)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ===============================================
-- INSERTAR USUARIOS DE PRUEBA
-- ===============================================

-- Insertar usuario administrador
INSERT INTO usuarios (username, email, password_hash, rol, is_active) 
VALUES ('admin', 'admin@riskmanager.com', 'pbkdf2:sha256:600000$ewJ1IBrTPdunimVs$c1e01d56779d94d0da7c066be0ede3bd73b3a6295f2f2bd9c9ed394bd5fdc5d4', 'admin', 1)
ON DUPLICATE KEY UPDATE password_hash = VALUES(password_hash);

-- Insertar usuario regular
INSERT INTO usuarios (username, email, password_hash, rol, is_active) 
VALUES ('usuario', 'usuario@riskmanager.com', 'pbkdf2:sha256:600000$w5C2qSNENK6fjmCH$7188074e0d8ac698ce2cc00185a1acfba29b5c2b5baa21d37a9e1e4a4e225bad', 'usuario', 1)
ON DUPLICATE KEY UPDATE password_hash = VALUES(password_hash);

-- ===============================================
-- DATOS DE PRUEBA (OPCIONAL)
-- ===============================================

-- Insertar algunas solicitudes de ejemplo
INSERT INTO solicitudes_riesgo (usuario_id, titulo, descripcion, categoria, prioridad, estado) VALUES
(2, 'Vulnerabilidad en sistema de autenticación', 'Se ha detectado una posible vulnerabilidad en el sistema de login que permite ataques de fuerza bruta. Es necesario implementar captcha y límite de intentos.', 'Seguridad', 'Alta', 'Abierto'),
(2, 'Fallo en servidor de base de datos', 'El servidor de base de datos principal presenta intermitencias que afectan el rendimiento de la aplicación. Se requiere mantenimiento preventivo.', 'Hardware', 'Crítica', 'En Revisión'),
(2, 'Actualización de software antivirus', 'Los equipos de la empresa requieren actualización del software antivirus a la última versión para mantener la protección contra amenazas recientes.', 'Software', 'Media', 'Abierto');

-- Insertar comentarios de ejemplo
INSERT INTO comentarios (solicitud_id, usuario_id, comentario) VALUES
(2, 1, 'Se ha programado el mantenimiento para el próximo fin de semana. Se notificará a todos los usuarios con 48 horas de anticipación.'),
(1, 1, 'Se recomienda implementar autenticación de dos factores como medida adicional de seguridad.');

-- ===============================================
-- VERIFICACIONES FINALES
-- ===============================================

-- Verificar usuarios creados
SELECT 'USUARIOS CREADOS:' as info;
SELECT id, username, email, rol, is_active, created_at FROM usuarios;

-- Verificar estructura de tablas
SELECT 'TABLAS CREADAS:' as info;
SHOW TABLES;

-- Verificar solicitudes (si se insertaron datos de prueba)
SELECT 'SOLICITUDES DE EJEMPLO:' as info;
SELECT sr.id, sr.titulo, sr.categoria, sr.prioridad, sr.estado, u.username as creado_por
FROM solicitudes_riesgo sr 
JOIN usuarios u ON sr.usuario_id = u.id;

-- ===============================================
-- CREDENCIALES PARA LA APLICACIÓN:
-- 
-- Administrador:
--   Usuario: admin
--   Contraseña: admin123
--
-- Usuario Regular:
--   Usuario: usuario
--   Contraseña: usuario123
-- ===============================================
