# MVP Plataforma VOD en Flask

![Flask](https://img.shields.io/badge/Flask-2.3.3-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Status](https://img.shields.io/badge/Status-Desarrollo-yellow)

## 📖 Descripción

Este proyecto implementa un MVP (Minimum Viable Product) de una plataforma de Video On Demand (VOD) utilizando Flask como framework web. La aplicación permite visualizar una lista de videos con funcionalidades básicas de búsqueda y ordenamiento, proporcionando una experiencia de usuario intuitiva y responsiva.

La aplicación utiliza una base de datos simulada (mock) para demostrar las capacidades del sistema sin necesidad de configuraciones complejas de base de datos. Incluye funcionalidades de filtrado por título, ordenamiento por fecha de subida y número de visualizaciones, todo implementado con un diseño moderno y responsivo.

## 🛠️ Stack Tecnológico

- **Python 3.11+**: Lenguaje de programación principal
- **Flask 2.3.3**: Framework web ligero para Python
- **Jinja2**: Motor de templates para renderizado dinámico de HTML
- **CSS3**: Estilos modernos con diseño responsivo
- **pytest**: Framework de testing para pruebas unitarias
- **pytest-flask**: Plugin de pytest para testing de aplicaciones Flask
- **Cline AI**: Asistente de desarrollo IA utilizado para el desarrollo del proyecto

## 🚀 Instalación y Ejecución

### Prerrequisitos

- Python 3.11 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd videoAppVSC
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   ```

3. **Activar entorno virtual**
   ```bash
   # En Windows
   venv\Scripts\activate
   
   # En macOS/Linux
   source venv/bin/activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ejecutar la aplicación**
   ```bash
   # Usando Flask directamente
   flask run
   
   # O usando el script Python
   python app.py
   ```

6. **Acceder a la aplicación**
   - Abrir navegador en: http://127.0.0.1:5000
   - Para acceso desde otros dispositivos en la red: http://[tu-ip]:5000

### Ejecución de pruebas

```bash
# Ejecutar todas las pruebas
pytest test_app.py -v

# Ejecutar pruebas específicas
pytest test_app.py::test_search -v
```

## ✨ Funcionalidades

### 🔍 Búsqueda de Videos
- **Filtrado por título**: Buscar videos usando términos específicos
- **Búsqueda case-insensitive**: No distingue entre mayúsculas y minúsculas
- **Resultados en tiempo real**: Filtrado dinámico sin recargar la página
- **Estado preservado**: El término de búsqueda se mantiene al cambiar ordenamiento

### 📊 Ordenamiento de Resultados
- **Por fecha de subida**: Ordenar videos de más recientes a más antiguos
- **Por número de visualizaciones**: Ordenar videos de más vistos a menos vistos
- **Ordenamiento combinado**: Aplicar filtros y ordenamiento simultáneamente

### 🎨 Interfaz de Usuario
- **Diseño responsivo**: Adaptable a dispositivos móviles y desktop
- **Navbar moderno**: Navegación clara con botones de autenticación (dummy)
- **Grid de videos**: Layout organizado en 3 columnas en desktop, 1 en móvil
- **Tarjetas de video**: Cada video se muestra con:
  - Imagen thumbnail (placeholder)
  - Título del video
  - Número de visualizaciones
  - Botones de interacción (Like/Comentarios)
- **Efectos hover**: Transiciones suaves y animaciones
- **Estado vacío**: Mensaje cuando no hay videos disponibles

### 🔧 Arquitectura Técnica
- **Funciones auxiliares**: Separación de lógica de negocio (`filter_videos`, `sort_videos`)
- **Base de datos mock**: Datos simulados en memoria para demostración
- **Documentación completa**: Docstrings en formato Google para todas las funciones
- **Testing comprehensivo**: 10 pruebas unitarias que cubren funcionalidades principales
- **Mantenibilidad**: Código limpio y bien estructurado

## 📁 Estructura del Proyecto

```
videoAppVSC/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias del proyecto
├── test_app.py           # Pruebas unitarias
├── README.md             # Documentación del proyecto
├── static/
│   └── style.css         # Estilos CSS externos
└── templates/
    └── index.html        # Template principal de la aplicación
```

## 🎯 Casos de Uso

### Usuario básico
1. Accede a la página principal
2. Ve una lista de videos disponibles
3. Puede buscar videos por título
4. Puede ordenar resultados por fecha o popularidad

### Casos de prueba implementados
- ✅ Búsqueda exitosa de videos existentes
- ✅ Búsqueda sin resultados
- ✅ Ordenamiento por número de visualizaciones
- ✅ Ordenamiento por fecha de subida
- ✅ Combinación de búsqueda y ordenamiento
- ✅ Búsqueda case-insensitive
- ✅ Parámetros inválidos no rompen la aplicación

## 🔮 Desarrollo futuro

- [ ] Integración con base de datos real (PostgreSQL/MySQL)
- [ ] Autenticación de usuarios real
- [ ] Subida de videos y gestión de contenido
- [ ] Sistema de comentarios funcional
- [ ] API REST para integración con otros servicios
- [ ] Notificaciones push para nuevos videos
- [ ] Analytics de visualización
- [ ] Modo oscuro en la interfaz

## 🏃‍♂️ Ejecutar en producción

Para ejecutar en producción, se recomienda:

1. Usar un servidor WSGI como Gunicorn
2. Configurar variables de entorno
3. Implementar HTTPS
4. Configurar logs de aplicación
5. Usar un proxy reverso como Nginx

```bash
# Ejemplo con Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 👥 Contribución

Este proyecto fue desarrollado como MVP para demostrar capacidades de desarrollo con Flask. Para contribuir:

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📞 Soporte

Para preguntas o problemas, abrir un issue en el repositorio del proyecto.

---

**Desarrollado con ❤️ usando Flask y Python**
