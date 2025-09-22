import os
import logging
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from database import init_database, Usuario, SolicitudRiesgo, Comentario, get_db_connection
from datetime import datetime

# Configuración de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear la aplicación Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu_clave_secreta_muy_segura_aqui_12345'

# Configurar Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Debes iniciar sesión para acceder a esta página.'
login_manager.login_message_category = 'warning'

@login_manager.user_loader
def load_user(user_id):
    return Usuario.get_by_id(int(user_id))

# Rutas de la aplicación

@app.route('/')
def index():
    """Redirige al dashboard si está autenticado, sino al login"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Por favor, ingresa usuario y contraseña.', 'error')
            return render_template('login.html')
        
        # Buscar el usuario en la base de datos
        user = Usuario.get_by_username(username)
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=True)
            flash(f'¡Bienvenido, {user.username}!', 'success')
            
            # Redirigir a la página solicitada originalmente o al dashboard
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    """Cerrar sesión"""
    username = current_user.username
    logout_user()
    flash(f'Has cerrado sesión correctamente, {username}.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Panel principal del sistema"""
    try:
        # Obtener estadísticas
        solicitudes = SolicitudRiesgo.get_all()
        
        stats = {
            'total': len(solicitudes),
            'abiertas': len([s for s in solicitudes if s.estado == 'Abierto']),
            'en_revision': len([s for s in solicitudes if s.estado == 'En Revisión']),
            'criticas': len([s for s in solicitudes if s.prioridad == 'Crítica'])
        }
        
        # Obtener las 5 solicitudes más recientes
        solicitudes_recientes = solicitudes[:5]
        
        return render_template('dashboard.html', 
                             stats=stats, 
                             solicitudes_recientes=solicitudes_recientes)
    except Exception as e:
        logger.error(f"Error en dashboard: {e}")
        flash('Error al cargar el dashboard.', 'error')
        return render_template('dashboard.html', stats={'total': 0, 'abiertas': 0, 'en_revision': 0, 'criticas': 0}, solicitudes_recientes=[])

@app.route('/nueva-solicitud', methods=['GET', 'POST'])
@login_required
def nueva_solicitud():
    """Crear una nueva solicitud de riesgo (solo usuarios)"""
    if current_user.rol != 'usuario':
        flash('Solo los usuarios pueden crear solicitudes.', 'error')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        descripcion = request.form.get('descripcion')
        categoria = request.form.get('categoria')
        prioridad = request.form.get('prioridad')
        
        # Validar campos obligatorios
        if not all([titulo, descripcion, categoria, prioridad]):
            flash('Todos los campos obligatorios deben ser completados.', 'error')
            return render_template('solicitud_form.html')
        
        # Crear nueva solicitud
        solicitud = SolicitudRiesgo(
            usuario_id=current_user.id,
            titulo=titulo,
            descripcion=descripcion,
            categoria=categoria,
            prioridad=prioridad,
            estado='Abierto'
        )
        
        if solicitud.save():
            flash('Solicitud creada exitosamente.', 'success')
            return redirect(url_for('ver_solicitud', id=solicitud.id))
        else:
            flash('Error al crear la solicitud. Inténtalo de nuevo.', 'error')
    
    return render_template('solicitud_form.html')

@app.route('/solicitudes')
@login_required
def listar_solicitudes():
    """Listar todas las solicitudes con filtros"""
    try:
        solicitudes = SolicitudRiesgo.get_all()
        
        # Aplicar filtros si existen
        estado_filtro = request.args.get('estado')
        prioridad_filtro = request.args.get('prioridad')
        categoria_filtro = request.args.get('categoria')
        
        if estado_filtro:
            solicitudes = [s for s in solicitudes if s.estado == estado_filtro]
        
        if prioridad_filtro:
            solicitudes = [s for s in solicitudes if s.prioridad == prioridad_filtro]
        
        if categoria_filtro:
            solicitudes = [s for s in solicitudes if s.categoria == categoria_filtro]
        
        return render_template('solicitudes_lista.html', solicitudes=solicitudes)
    except Exception as e:
        logger.error(f"Error listando solicitudes: {e}")
        flash('Error al cargar las solicitudes.', 'error')
        return render_template('solicitudes_lista.html', solicitudes=[])

@app.route('/solicitud/<int:id>')
@login_required
def ver_solicitud(id):
    """Ver detalles de una solicitud específica"""
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            flash('Solicitud no encontrada.', 'error')
            return redirect(url_for('listar_solicitudes'))
        
        # Obtener información del usuario que creó la solicitud
        usuario = Usuario.get_by_id(solicitud.usuario_id)
        username = usuario.username if usuario else 'Desconocido'
        
        # Obtener comentarios
        comentarios = Comentario.get_by_solicitud(id)
        
        return render_template('solicitud_detalle.html', 
                             solicitud=solicitud, 
                             username=username,
                             comentarios=comentarios)
    except Exception as e:
        logger.error(f"Error viendo solicitud {id}: {e}")
        flash('Error al cargar la solicitud.', 'error')
        return redirect(url_for('listar_solicitudes'))

@app.route('/solicitud/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_solicitud(id):
    """Editar estado de una solicitud (solo admin) o agregar comentario"""
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            flash('Solicitud no encontrada.', 'error')
            return redirect(url_for('listar_solicitudes'))
        
        if request.method == 'POST':
            # Solo admin puede cambiar estado
            if current_user.rol == 'admin':
                nuevo_estado = request.form.get('estado')
                if nuevo_estado and nuevo_estado != solicitud.estado:
                    solicitud.estado = nuevo_estado
                    if solicitud.save():
                        flash('Estado de la solicitud actualizado exitosamente.', 'success')
                    else:
                        flash('Error al actualizar el estado.', 'error')
            
            # Agregar comentario si se proporciona
            comentario_texto = request.form.get('comentario')
            if comentario_texto and comentario_texto.strip():
                comentario = Comentario(
                    solicitud_id=id,
                    usuario_id=current_user.id,
                    comentario=comentario_texto.strip()
                )
                if comentario.save():
                    flash('Comentario agregado exitosamente.', 'success')
                else:
                    flash('Error al agregar el comentario.', 'error')
            
            return redirect(url_for('ver_solicitud', id=id))
        
        # Obtener comentarios para mostrar en el formulario
        comentarios = Comentario.get_by_solicitud(id)
        return render_template('solicitud_admin.html', solicitud=solicitud, comentarios=comentarios)
    except Exception as e:
        logger.error(f"Error editando solicitud {id}: {e}")
        flash('Error al cargar la solicitud para editar.', 'error')
        return redirect(url_for('listar_solicitudes'))

@app.route('/solicitud/<int:id>/eliminar', methods=['POST'])
@login_required
def eliminar_solicitud(id):
    """Eliminar una solicitud (solo admin)"""
    if current_user.rol != 'admin':
        flash('Solo los administradores pueden eliminar solicitudes.', 'error')
        return redirect(url_for('listar_solicitudes'))
    
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            flash('Solicitud no encontrada.', 'error')
            return redirect(url_for('listar_solicitudes'))
        
        if solicitud.delete():
            flash('Solicitud eliminada exitosamente.', 'success')
        else:
            flash('Error al eliminar la solicitud.', 'error')
        
        return redirect(url_for('listar_solicitudes'))
    except Exception as e:
        logger.error(f"Error eliminando solicitud {id}: {e}")
        flash('Error al eliminar la solicitud.', 'error')
        return redirect(url_for('listar_solicitudes'))

@app.route('/solicitud/<int:id>/gestionar', methods=['GET', 'POST'])
@login_required
def gestionar_solicitud(id):
    """Panel de gestión para administradores"""
    if current_user.rol != 'admin':
        flash('Solo los administradores pueden gestionar solicitudes.', 'error')
        return redirect(url_for('ver_solicitud', id=id))
    
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            flash('Solicitud no encontrada.', 'error')
            return redirect(url_for('listar_solicitudes'))
        
        # Obtener comentarios
        comentarios = Comentario.get_by_solicitud(id)
        
        if request.method == 'POST':
            # Cambiar estado
            if 'estado' in request.form:
                nuevo_estado = request.form['estado']
                solicitud.estado = nuevo_estado
                solicitud.save()
                flash(f'Estado cambiado a {nuevo_estado}', 'success')
            
            # Agregar comentario
            if 'comentario' in request.form and request.form['comentario'].strip():
                comentario_texto = request.form['comentario'].strip()
                comentario = Comentario(
                    solicitud_id=id,
                    usuario_id=current_user.id,
                    comentario=comentario_texto
                )
                comentario.save()
                flash('Comentario agregado exitosamente.', 'success')
            
            return redirect(url_for('gestionar_solicitud', id=id))
        
        return render_template('solicitud_admin.html', 
                             solicitud=solicitud, 
                             comentarios=comentarios)
        
    except Exception as e:
        logger.error(f"Error gestionando solicitud {id}: {e}")
        flash('Error al cargar el panel de gestión.', 'error')
        return redirect(url_for('listar_solicitudes'))

# API endpoints para AJAX
@app.route('/api/solicitud/<int:id>/estado', methods=['POST'])
@login_required
def cambiar_estado_ajax(id):
    """API para cambiar estado de solicitud sin recargar página"""
    if current_user.rol != 'admin':
        return jsonify({'success': False, 'message': 'No autorizado'}), 403
    
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            return jsonify({'success': False, 'message': 'Solicitud no encontrada'}), 404
        
        nuevo_estado = request.json.get('estado')
        if not nuevo_estado:
            return jsonify({'success': False, 'message': 'Estado requerido'}), 400
        
        solicitud.estado = nuevo_estado
        solicitud.save()
        
        return jsonify({
            'success': True, 
            'message': f'Estado cambiado a {nuevo_estado}',
            'nuevo_estado': nuevo_estado
        })
        
    except Exception as e:
        logger.error(f"Error cambiando estado solicitud {id}: {e}")
        return jsonify({'success': False, 'message': 'Error interno del servidor'}), 500

@app.route('/api/solicitud/<int:id>/comentario', methods=['POST'])
@login_required
def agregar_comentario_ajax(id):
    """API para agregar comentario sin recargar página"""
    try:
        solicitud = SolicitudRiesgo.get_by_id(id)
        if not solicitud:
            return jsonify({'success': False, 'message': 'Solicitud no encontrada'}), 404
        
        comentario_texto = request.json.get('comentario', '').strip()
        if not comentario_texto:
            return jsonify({'success': False, 'message': 'Comentario requerido'}), 400
        
        from datetime import datetime
        fecha_actual = datetime.now()
        
        comentario = Comentario(
            solicitud_id=id,
            usuario_id=current_user.id,
            comentario=comentario_texto,
            fecha_comentario=fecha_actual
        )
        
        if comentario.save():
            comentario_data = {
                'id': comentario.id,
                'comentario': comentario.comentario,
                'username': current_user.username,
                'rol': current_user.rol,
                'fecha_comentario': fecha_actual.strftime('%d/%m/%Y a las %H:%M')
            }
            
            return jsonify({
                'success': True, 
                'message': 'Comentario agregado exitosamente',
                'comentario': comentario_data
            })
        else:
            return jsonify({'success': False, 'message': 'Error al guardar el comentario'}), 500
        
    except Exception as e:
        logger.error(f"Error agregando comentario solicitud {id}: {e}")
        return jsonify({'success': False, 'message': 'Error interno del servidor'}), 500

# Manejo de errores
@app.errorhandler(404)
def not_found_error(error):
    flash('Página no encontrada.', 'error')
    return redirect(url_for('dashboard'))

@app.errorhandler(500)
def internal_error(error):
    flash('Error interno del servidor.', 'error')
    return redirect(url_for('dashboard'))

# Función para inicializar la aplicación
def create_app():
    """Factory function para crear la aplicación"""
    # Inicializar la base de datos
    if init_database():
        logger.info("Base de datos inicializada correctamente")
    else:
        logger.error("Error al inicializar la base de datos")
    
    return app

if __name__ == '__main__':
    # Crear la aplicación
    app = create_app()
    
    # Ejecutar la aplicación
    app.run(debug=True, host='0.0.0.0', port=5002)
