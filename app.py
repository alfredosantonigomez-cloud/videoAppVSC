"""VideoApp - Aplicación Flask para mostrar y buscar videos.

Este módulo implementa una aplicación web Flask que muestra una lista de videos
con funcionalidades de búsqueda y ordenamiento. Los videos se almacenan en una
base de datos simulada (mock_videos) y se pueden filtrar por título y ordenar
por fecha de subida o número de visualizaciones.

La aplicación utiliza Jinja2 para renderizar templates HTML y CSS externo para
el diseño responsivo. Incluye funciones auxiliares para filtrado y ordenamiento
que facilitan la mantenibilidad del código.

Autor: Sistema de desarrollo
Versión: 1.0.0
Fecha: 2025-10-29
"""

from flask import Flask, render_template, request

# Configuración de la aplicación Flask
app = Flask(__name__)

# Lista global de videos simulados que actúa como base de datos mock
mock_videos = [
    {
        'id': 1,
        'title': 'Introducción a Python',
        'description': 'Un video completo sobre los fundamentos de Python para principiantes.',
        'video_url': 'https://example.com/video/python-intro',
        'thumbnail_url': 'https://via.placeholder.com/300x200/0066cc/ffffff?text=Python',
        'views': 15000,
        'likes': 1200,
        'upload_date': '2025-10-15'
    },
    {
        'id': 2,
        'title': 'Flask para Desarrollo Web',
        'description': 'Aprende a crear aplicaciones web con Flask paso a paso.',
        'video_url': 'https://example.com/video/flask-tutorial',
        'thumbnail_url': 'https://via.placeholder.com/300x200/28a745/ffffff?text=Flask',
        'views': 8500,
        'likes': 750,
        'upload_date': '2025-10-20'
    },
    {
        'id': 3,
        'title': 'CSS y Diseño Responsivo',
        'description': 'Domina CSS y crea sitios web que se adaptan a cualquier dispositivo.',
        'video_url': 'https://example.com/video/css-responsive',
        'thumbnail_url': 'https://via.placeholder.com/300x200/dc3545/ffffff?text=CSS',
        'views': 22000,
        'likes': 1850,
        'upload_date': '2025-10-25'
    },
    {
        'id': 4,
        'title': 'JavaScript ES6+',
        'description': 'Características modernas de JavaScript que todo desarrollador debe conocer.',
        'video_url': 'https://example.com/video/javascript-es6',
        'thumbnail_url': 'https://via.placeholder.com/300x200/ffc107/000000?text=JavaScript',
        'views': 12000,
        'likes': 950,
        'upload_date': '2025-10-28'
    }
]

def filter_videos(videos, query):
    """Filtra una lista de videos basado en el término de búsqueda.
    
    Esta función auxiliar filtra los videos según un término de búsqueda que
    se busca de forma case-insensitive en el título de cada video.
    
    Args:
        videos (list): Lista de diccionarios con información de videos.
            Cada video debe contener al menos el campo 'title'.
        query (str): Término de búsqueda para filtrar videos.
            Si está vacío, se devuelven todos los videos.
    
    Returns:
        list: Nueva lista con solo los videos cuyo título contiene el término
            de búsqueda (case-insensitive). Si query está vacío, devuelve
            una copia de la lista original.
            
    Examples:
        >>> videos = [{'title': 'Python Tutorial'}, {'title': 'JavaScript Guide'}]
        >>> filter_videos(videos, 'python')
        [{'title': 'Python Tutorial'}]
        
        >>> filter_videos(videos, '')
        [{'title': 'Python Tutorial'}, {'title': 'JavaScript Guide'}]
    """
    if not query:
        return videos.copy()
    
    return [
        video for video in videos 
        if query.lower() in video['title'].lower()
    ]

def sort_videos(videos, sort_key):
    """Ordena una lista de videos según el criterio especificado.
    
    Esta función auxiliar permite ordenar videos por fecha de subida (más recientes
    primero) o por número de visualizaciones (más vistas primero). El ordenamiento
    es destructivo para la lista de entrada, por lo que se trabaja con una copia.
    
    Args:
        videos (list): Lista de diccionarios con información de videos.
            Debe contener campos 'upload_date' y/o 'views' según sort_key.
        sort_key (str): Clave que determina el criterio de ordenamiento.
            - 'date': Ordena por upload_date descendente (más recientes primero)
            - 'views': Ordena por views descendente (más vistas primero)
            - '' o None: No aplica ordenamiento, devuelve copia original
            
    Returns:
        list: Nueva lista ordenada según el criterio especificado.
            Si sort_key es inválido, devuelve una copia sin ordenar.
            
    Examples:
        >>> videos = [{'title': 'Video A', 'views': 100}, {'title': 'Video B', 'views': 200}]
        >>> sort_videos(videos, 'views')
        [{'title': 'Video B', 'views': 200}, {'title': 'Video A', 'views': 100}]
    """
    videos_copy = videos.copy()
    
    if sort_key == 'date':
        videos_copy.sort(key=lambda x: x['upload_date'], reverse=True)
    elif sort_key == 'views':
        videos_copy.sort(key=lambda x: x['views'], reverse=True)
    
    return videos_copy

@app.route('/')
def index():
    """Ruta principal que maneja la visualización de videos con búsqueda y ordenamiento.
    
    Esta función Flask maneja las requests GET a la ruta raíz (/). Procesa parámetros
    de consulta URL para filtrar y ordenar videos, luego renderiza el template
    index.html con los resultados procesados.
    
    Args:
        No toma argumentos directos. Lee parámetros de request.args:
        - q (str): Término de búsqueda para filtrar videos por título
        - sort_by (str): Criterio de ordenamiento ('date' o 'views')
    
    Returns:
        str: HTML renderizado del template index.html con la lista de videos
            filtrados y ordenados, y los parámetros de búsqueda y ordenamiento
            para mantener estado en la interfaz de usuario.
            
    Raises:
        500: Si hay error interno del servidor (诚恳ado por Flask automáticamente)
        
    Examples:
        Request a /?q=python&sort_by=views devolverá videos filtrados por 'python'
        ordenados por número de visualizaciones (descendente).
        
        Request a /?sort_by=date devolverá todos los videos ordenados por fecha
        de subida (más recientes primero).
    """
    # Obtener parámetros de búsqueda y ordenamiento de la URL
    search_query = request.args.get('q', '').strip()
    sort_by = request.args.get('sort_by', '')
    
    # Aplicar filtrado y ordenamiento usando funciones auxiliares
    filtered_videos = filter_videos(mock_videos, search_query)
    filtered_videos = sort_videos(filtered_videos, sort_by)
    
    # Renderizar template con datos procesados
    return render_template('index.html', 
                         videos=filtered_videos, 
                         search_query=search_query, 
                         sort_by=sort_by)

if __name__ == '__main__':
    """Punto de entrada principal para ejecutar la aplicación Flask.
    
    Este bloque de código se ejecuta solo cuando el script se ejecuta directamente
    (no cuando se importa como módulo). Inicia el servidor de desarrollo Flask
    en el puerto 5000, escuchando en todas las interfaces de red (0.0.0.0).
    
    Args:
        No toma argumentos desde línea de comandos. Configuración hardcodeada:
        - host: '0.0.0.0' (escucha en todas las interfaces de red)
        - port: 5000 (puerto estándar para desarrollo Flask)
        
    Examples:
        Para ejecutar la aplicación:
        $ python app.py
        
        La aplicación estará disponible en:
        - http://127.0.0.1:5000 (localhost)
        - http://[IP-DE-RED]:5000 (accesible desde otros dispositivos)
        
    Note:
        - Esto es para desarrollo únicamente. Para producción usar WSGI server.
        - Debug mode está desactivado por defecto en esta configuración.
        - Presiona Ctrl+C para detener el servidor.
    """
    app.run(host='0.0.0.0', port=5000)
