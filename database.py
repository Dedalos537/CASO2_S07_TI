import pymysql
from werkzeug.security import generate_password_hash
import logging

# Configuración de la base de datos
DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Rucula_530',
    'database': 'gestion_riesgos',
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

def get_db_connection():
    """Obtiene una conexión a la base de datos MySQL"""
    try:
        connection = pymysql.connect(**DATABASE_CONFIG)
        return connection
    except Exception as e:
        logging.error(f"Error conectando a la base de datos: {e}")
        return None

def init_database():
    """Inicializa la base de datos y crea las tablas necesarias"""
    try:
        # Conectar sin especificar la base de datos para crearla
        connection = pymysql.connect(
            host=DATABASE_CONFIG['host'],
            user=DATABASE_CONFIG['user'],
            password=DATABASE_CONFIG['password'],
            charset=DATABASE_CONFIG['charset']
        )
        
        with connection.cursor() as cursor:
            # Crear la base de datos si no existe
            cursor.execute("CREATE DATABASE IF NOT EXISTS gestion_riesgos")
            cursor.execute("USE gestion_riesgos")
            
            # Crear tabla de usuarios con roles
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(80) UNIQUE NOT NULL,
                    email VARCHAR(120) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    rol ENUM('usuario', 'admin') DEFAULT 'usuario',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT TRUE
                )
            """)
            
            # Crear tabla de solicitudes de riesgos
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS solicitudes_riesgo (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    usuario_id INT NOT NULL,
                    titulo VARCHAR(200) NOT NULL,
                    descripcion TEXT NOT NULL,
                    categoria ENUM('Seguridad', 'Hardware', 'Software', 'Red', 'Datos', 'Otros') NOT NULL,
                    prioridad ENUM('Baja', 'Media', 'Alta', 'Crítica') NOT NULL,
                    estado ENUM('Abierto', 'En Revisión', 'Cerrado') DEFAULT 'Abierto',
                    fecha_solicitud TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            """)
            
            # Crear tabla de comentarios
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS comentarios (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    solicitud_id INT NOT NULL,
                    usuario_id INT NOT NULL,
                    comentario TEXT NOT NULL,
                    fecha_comentario TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (solicitud_id) REFERENCES solicitudes_riesgo(id) ON DELETE CASCADE,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            """)
            
            # Crear usuario administrador por defecto si no existe
            cursor.execute("SELECT COUNT(*) FROM usuarios WHERE username = 'admin'")
            result = cursor.fetchone()
            
            if result[0] == 0:
                admin_password_hash = generate_password_hash('admin123')
                cursor.execute("""
                    INSERT INTO usuarios (username, email, password_hash, rol) 
                    VALUES ('admin', 'admin@sistema.com', %s, 'admin')
                """, (admin_password_hash,))
                
                # Crear usuario de ejemplo
                user_password_hash = generate_password_hash('usuario123')
                cursor.execute("""
                    INSERT INTO usuarios (username, email, password_hash, rol) 
                    VALUES ('usuario', 'usuario@sistema.com', %s, 'usuario')
                """, (user_password_hash,))
                
                print("Usuarios creados:")
                print("- admin / admin123 (Administrador)")
                print("- usuario / usuario123 (Usuario)")
        
        connection.commit()
        connection.close()
        print("Base de datos inicializada correctamente")
        return True
        
    except Exception as e:
        logging.error(f"Error inicializando la base de datos: {e}")
        return False

class Usuario:
    def __init__(self, id, username, email, password_hash, rol='usuario'):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.rol = rol
        
    def is_authenticated(self):
        return True
        
    def is_active(self):
        return True
        
    def is_anonymous(self):
        return False
        
    def get_id(self):
        return str(self.id)
    
    def is_admin(self):
        return self.rol == 'admin'
    
    @staticmethod
    def get_by_username(username):
        """Obtiene un usuario por su nombre de usuario"""
        connection = get_db_connection()
        if not connection:
            return None
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, username, email, password_hash, rol FROM usuarios WHERE username = %s AND is_active = TRUE", (username,))
                result = cursor.fetchone()
                if result:
                    return Usuario(result['id'], result['username'], result['email'], result['password_hash'], result['rol'])
                return None
        except Exception as e:
            logging.error(f"Error obteniendo usuario: {e}")
            return None
        finally:
            connection.close()
    
    @staticmethod
    def get_by_id(user_id):
        """Obtiene un usuario por su ID"""
        connection = get_db_connection()
        if not connection:
            return None
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, username, email, password_hash, rol FROM usuarios WHERE id = %s AND is_active = TRUE", (user_id,))
                result = cursor.fetchone()
                if result:
                    return Usuario(result['id'], result['username'], result['email'], result['password_hash'], result['rol'])
                return None
        except Exception as e:
            logging.error(f"Error obteniendo usuario por ID: {e}")
            return None
        finally:
            connection.close()

class SolicitudRiesgo:
    def __init__(self, id=None, usuario_id=None, titulo=None, descripcion=None, 
                 categoria=None, prioridad=None, estado='Abierto', 
                 fecha_solicitud=None, fecha_actualizacion=None):
        self.id = id
        self.usuario_id = usuario_id
        self.titulo = titulo
        self.descripcion = descripcion
        self.categoria = categoria
        self.prioridad = prioridad
        self.estado = estado
        self.fecha_solicitud = fecha_solicitud
        self.fecha_actualizacion = fecha_actualizacion
    
    def save(self):
        """Guarda la solicitud en la base de datos"""
        connection = get_db_connection()
        if not connection:
            return False
            
        try:
            with connection.cursor() as cursor:
                if self.id is None:  # Nueva solicitud
                    cursor.execute("""
                        INSERT INTO solicitudes_riesgo 
                        (usuario_id, titulo, descripcion, categoria, prioridad, estado)
                        VALUES (%s, %s, %s, %s, %s, %s)
                    """, (self.usuario_id, self.titulo, self.descripcion, self.categoria, 
                          self.prioridad, self.estado))
                    self.id = cursor.lastrowid
                else:  # Actualizar solicitud existente (solo estado por admin)
                    cursor.execute("""
                        UPDATE solicitudes_riesgo 
                        SET estado=%s
                        WHERE id=%s
                    """, (self.estado, self.id))
                
                connection.commit()
                return True
        except Exception as e:
            logging.error(f"Error guardando solicitud: {e}")
            return False
        finally:
            connection.close()
    
    @staticmethod
    def get_all():
        """Obtiene todas las solicitudes de riesgo"""
        connection = get_db_connection()
        if not connection:
            return []
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT sr.*, u.username 
                    FROM solicitudes_riesgo sr 
                    JOIN usuarios u ON sr.usuario_id = u.id 
                    ORDER BY sr.fecha_solicitud DESC
                """)
                results = cursor.fetchall()
                solicitudes = []
                for row in results:
                    solicitud = SolicitudRiesgo(
                        id=row['id'], usuario_id=row['usuario_id'], titulo=row['titulo'], 
                        descripcion=row['descripcion'], categoria=row['categoria'], 
                        prioridad=row['prioridad'], estado=row['estado'],
                        fecha_solicitud=row['fecha_solicitud'], fecha_actualizacion=row['fecha_actualizacion']
                    )
                    solicitud.username = row['username']
                    solicitudes.append(solicitud)
                return solicitudes
        except Exception as e:
            logging.error(f"Error obteniendo solicitudes: {e}")
            return []
        finally:
            connection.close()
    
    @staticmethod
    def get_by_id(solicitud_id):
        """Obtiene una solicitud por su ID"""
        connection = get_db_connection()
        if not connection:
            return None
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM solicitudes_riesgo WHERE id = %s", (solicitud_id,))
                result = cursor.fetchone()
                if result:
                    return SolicitudRiesgo(
                        id=result['id'], usuario_id=result['usuario_id'], titulo=result['titulo'], 
                        descripcion=result['descripcion'], categoria=result['categoria'], prioridad=result['prioridad'],
                        estado=result['estado'], fecha_solicitud=result['fecha_solicitud'], 
                        fecha_actualizacion=result['fecha_actualizacion']
                    )
                return None
        except Exception as e:
            logging.error(f"Error obteniendo solicitud por ID: {e}")
            return None
        finally:
            connection.close()
    
    def delete(self):
        """Elimina la solicitud de la base de datos"""
        connection = get_db_connection()
        if not connection:
            return False
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM solicitudes_riesgo WHERE id = %s", (self.id,))
                connection.commit()
                return True
        except Exception as e:
            logging.error(f"Error eliminando solicitud: {e}")
            return False
        finally:
            connection.close()

class Comentario:
    def __init__(self, id=None, solicitud_id=None, usuario_id=None, comentario=None, fecha_comentario=None):
        self.id = id
        self.solicitud_id = solicitud_id
        self.usuario_id = usuario_id
        self.comentario = comentario
        self.fecha_comentario = fecha_comentario
    
    def save(self):
        """Guarda el comentario en la base de datos"""
        connection = get_db_connection()
        if not connection:
            return False
            
        try:
            with connection.cursor() as cursor:
                from datetime import datetime
                if not self.fecha_comentario:
                    self.fecha_comentario = datetime.now()
                    
                cursor.execute("""
                    INSERT INTO comentarios (solicitud_id, usuario_id, comentario, fecha_comentario)
                    VALUES (%s, %s, %s, %s)
                """, (self.solicitud_id, self.usuario_id, self.comentario, self.fecha_comentario))
                self.id = cursor.lastrowid
                connection.commit()
                return True
        except Exception as e:
            logging.error(f"Error guardando comentario: {e}")
            return False
        finally:
            connection.close()
    
    @staticmethod
    def get_by_solicitud(solicitud_id):
        """Obtiene todos los comentarios de una solicitud"""
        connection = get_db_connection()
        if not connection:
            return []
            
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT c.*, u.username, u.rol 
                    FROM comentarios c 
                    JOIN usuarios u ON c.usuario_id = u.id 
                    WHERE c.solicitud_id = %s 
                    ORDER BY c.fecha_comentario ASC
                """, (solicitud_id,))
                results = cursor.fetchall()
                comentarios = []
                for row in results:
                    comentario = Comentario(
                        id=row['id'], solicitud_id=row['solicitud_id'], usuario_id=row['usuario_id'],
                        comentario=row['comentario'], fecha_comentario=row['fecha_comentario']
                    )
                    comentario.username = row['username']
                    comentario.rol = row['rol']
                    comentarios.append(comentario)
                return comentarios
        except Exception as e:
            logging.error(f"Error obteniendo comentarios: {e}")
            return []
        finally:
            connection.close()

if __name__ == '__main__':
    # Inicializar la base de datos
    init_database()
    
    # Crear usuarios de prueba
    try:
        connection = get_db_connection()
        if connection:
            with connection.cursor() as cursor:
                # Crear usuario admin
                cursor.execute("""
                    INSERT IGNORE INTO usuarios (username, email, password_hash, rol)
                    VALUES (%s, %s, %s, %s)
                """, ('admin', 'admin@riskmanager.com', generate_password_hash('admin123'), 'admin'))
                
                # Crear usuario regular
                cursor.execute("""
                    INSERT IGNORE INTO usuarios (username, email, password_hash, rol)
                    VALUES (%s, %s, %s, %s)
                """, ('usuario', 'usuario@riskmanager.com', generate_password_hash('usuario123'), 'usuario'))
                
                connection.commit()
                print("Usuarios creados:")
                print("- admin / admin123 (Administrador)")
                print("- usuario / usuario123 (Usuario)")
            connection.close()
        
    except Exception as e:
        print(f"Error creando usuarios: {e}")
        
    logging.info("Base de datos inicializada correctamente")
