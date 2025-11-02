import pytest
import app

@pytest.fixture
def client():
    """Fixture de pytest para crear un cliente de prueba de la aplicación Flask."""
    app.app.config['TESTING'] = True
    with app.app.test_client() as client:
        yield client

def test_index_route(client):
    """Prueba que la ruta raíz (/) devuelve un código de estado 200."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'VideoApp' in response.data

def test_search(client):
    """
    Prueba que la funcionalidad de búsqueda funciona correctamente.
    
    Busca "Python" y verifica que el video correcto está en la respuesta.
    """
    # Buscar "Python" - debería encontrar "Introducción a Python"
    response = client.get('/?q=Python')
    
    assert response.status_code == 200
    # Usar decode para manejar caracteres especiales
    content = response.data.decode('utf-8')
    assert 'Introducción a Python' in content
    
    # Verificar que el HTML contiene el thumbnail del video
    assert b'via.placeholder.com' in response.data
    
    # Verificar que las visualizaciones están presentes
    assert b'15000' in response.data

def test_search_no_results(client):
    """Prueba la búsqueda con un término que no existe."""
    response = client.get('/?q=VideoInexistente')
    
    assert response.status_code == 200
    # Debería mostrar el estado vacío
    content = response.data.decode('utf-8')
    assert 'No hay videos disponibles' in content
    
    # Verificar que ningún video aparece
    assert 'Introducción a Python' not in content
    assert 'Flask para Desarrollo Web' not in content

def test_sort_views(client):
    """
    Prueba que el ordenamiento por vistas funciona correctamente.
    
    Ordena por "views" y verifica que el video con más vistas aparece primero.
    """
    response = client.get('/?sort_by=views')
    
    assert response.status_code == 200
    
    # El video con más vistas es "CSS y Diseño Responsivo" (22,000 vistas)
    # Debe aparecer antes que "Flask para Desarrollo Web" (8,500 vistas)
    
    # Verificar que el HTML contiene ambos videos
    content = response.data.decode('utf-8')
    assert 'CSS y Diseño Responsivo' in content
    assert '22000' in content  # CSS tiene 22,000 vistas
    assert 'Flask para Desarrollo Web' in content
    
    # CSS debería aparecer antes en el HTML debido al ordenamiento por vistas
    css_index = content.find('CSS y Diseño Responsivo')
    flask_index = content.find('Flask para Desarrollo Web')
    
    assert css_index < flask_index, "CSS video should appear before Flask due to higher view count"

def test_sort_date(client):
    """Prueba que el ordenamiento por fecha funciona correctamente."""
    response = client.get('/?sort_by=date')
    
    assert response.status_code == 200
    
    content = response.data.decode('utf-8')
    
    # Verificar que los videos están presentes
    assert 'JavaScript ES6+' in content  # Más reciente (2025-10-28)
    assert 'Introducción a Python' in content  # Más antiguo (2025-10-15)
    
    # Verificar el orden: JavaScript (más reciente) debe aparecer antes que Python
    js_index = content.find('JavaScript ES6+')
    python_index = content.find('Introducción a Python')
    
    assert js_index < python_index, "JavaScript video should appear before Python due to newer date"

def test_combined_search_and_sort(client):
    """Prueba la combinación de búsqueda y ordenamiento."""
    # Buscar videos que contengan "Diseño" y ordenar por vistas
    response = client.get('/?q=Diseño&sort_by=views')
    
    assert response.status_code == 200
    
    content = response.data.decode('utf-8')
    
    # Solo debería aparecer "CSS y Diseño Responsivo"
    assert 'CSS y Diseño Responsivo' in content
    assert 'Introducción a Python' not in content
    assert 'Flask para Desarrollo Web' not in content

def test_empty_search_query(client):
    """Prueba que la búsqueda vacía devuelve todos los videos."""
    response = client.get('/?q=')
    
    assert response.status_code == 200
    
    # Debería mostrar todos los videos
    content = response.data.decode('utf-8')
    assert 'Introducción a Python' in content
    assert 'Flask para Desarrollo Web' in content
    assert 'CSS y Diseño Responsivo' in content
    assert 'JavaScript ES6+' in content

def test_invalid_sort_parameter(client):
    """Prueba que parámetros de ordenamiento inválidos no rompen la aplicación."""
    response = client.get('/?sort_by=invalid')
    
    assert response.status_code == 200
    
    # Debería funcionar normalmente (sin ordenamiento)
    assert b'VideoApp' in response.data

def test_search_case_insensitive(client):
    """Prueba que la búsqueda es case-insensitive."""
    response1 = client.get('/?q=PYTHON')  # Mayúsculas
    response2 = client.get('/?q=python')  # Minúsculas
    
    assert response1.status_code == 200
    assert response2.status_code == 200
    
    # Ambos deberían devolver el mismo resultado
    content1 = response1.data.decode('utf-8')
    content2 = response2.data.decode('utf-8')
    assert 'Introducción a Python' in content1
    assert 'Introducción a Python' in content2

def test_video_data_structure(client):
    """Prueba que la estructura de datos de los videos es correcta."""
    response = client.get('/')
    
    assert response.status_code == 200
    
    content = response.data.decode('utf-8')
    
    # Verificar que todos los campos esperados están presentes
    assert 'video-title' in content
    assert 'visualizaciones' in content
    assert 'Like' in content
    assert 'Comentarios' in content
