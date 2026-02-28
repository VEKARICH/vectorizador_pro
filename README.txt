#Vectorizador PRO

Aplicación profesional desarrollada en Python para convertir imágenes y PDF en archivos SVG vectoriales utilizando Potrace.

Diseñada con arquitectura modular, interfaz moderna tipo software profesional y preparada para evolucionar a producto comercial.

---

![App Preview](assets/app_preview.png)

---

## Características

- Interfaz moderna con tema oscuro
- Panel dividido redimensionable (tipo software profesional)
- Drag & Drop real
- Soporte batch (múltiples archivos)
- Soporte PNG, JPG, JPEG y PDF
- Vista previa con scroll
- Zoom con rueda del mouse
- Slider de zoom
- Cancelación de proceso
- Barra de progreso
- Arquitectura modular profesional
- Preparado para versión DEMO / PRO

---

## Tecnologías utilizadas

- Python 3.11+
- Tkinter
- tkinterdnd2
- Pillow
- Potrace
- ImageMagick (para PDF)
- Subprocess control
- Arquitectura desacoplada UI / Engine

---

## Arquitectura del proyecto

vectorizador_pro/
│
├── src/
│ ├── main.py # Punto de entrada
│ ├── ui.py # Interfaz gráfica
│ ├── converter.py # Motor de vectorización
│ └── config.py # Configuración persistente
│
├── requirements.txt
├── README.md
└── .gitignore


### Separación de responsabilidades

- `main.py` → Inicializa la aplicación
- `ui.py` → Maneja interfaz, eventos y renderizado
- `converter.py` → Ejecuta Potrace e ImageMagick
- `config.py` → Maneja persistencia de configuración

Esta estructura permite escalabilidad, mantenimiento y evolución hacia producto comercial.

---

## Requisitos del sistema

Antes de ejecutar la aplicación debes instalar:

---

### ️Potrace (OBLIGATORIO)

Descargar desde:
http://potrace.sourceforge.net/

Verificar instalación:

potrace --version

Debe mostrar la versión instalada.

---

### ImageMagick (Para soporte PDF)

Descargar desde:
https://imagemagick.org/

Durante instalación marcar:

- "Install legacy utilities"
- "Add to PATH"

Verificar instalación:


magick --version


---

## Instalación (Windows)

Clonar repositorio:

git clone https://github.com/TUUSUARIO/vectorizador_pro.git

cd vectorizador-pro

Crear entorno virtual:


python -m venv .venv
.venv\Scripts\Activate.ps1


Instalar dependencias:

pip install -r requirements.txt


---

## ▶ Ejecutar la aplicación


python src/main.py


---

## Flujo de uso

1. Arrastra una imagen o PDF
2. O usa el botón "Agregar"
3. Ajusta zoom si lo deseas
4. Click en "Vectorizar"
5. Se genera automáticamente un archivo `.svg` en la misma carpeta

---

## Notas importantes

- PDF convierte solo la primera página
- Potrace debe estar agregado al PATH
- ImageMagick es obligatorio para soporte PDF
- Cancelación termina el proceso externo en ejecución
- El SVG se guarda en la misma carpeta del archivo original

---

## Estado del proyecto

Versión actual: v1.0  
Estado: Funcional  
Arquitectura preparada para:

- Guardado avanzado de configuración (DPI, threshold, etc.)
- Sistema DEMO / PRO
- Generación de ejecutable (.exe)
- Instalador profesional
- Sistema de licencia
- Firma digital
- Versión comercial

---

## Roadmap

Próximas mejoras:

- Renderización directa del SVG generado
- Fondo tipo tablero transparente
- Zoom centrado en el cursor
- Sistema de activación por licencia
- Marca de agua en versión DEMO
- Generación automática de instalador
- Firma digital del ejecutable

---

## Autor

Proyecto desarrollado como herramienta profesional para portafolio técnico y base para futura comercialización.

---

## Licencia

Actualmente en desarrollo.

Licencia definitiva será definida antes de