# Instalación y puesta en marcha (Windows 11)

Guía preparada para este equipo y este repositorio. Las instalaciones de Python y las bibliotecas del proyecto quedan aisladas de Conda/Python global.

## 0. Preparación

1. Ejecuta Windows Update y reinicia si lo solicita.
2. Instala el controlador de gráficos recomendado por Lenovo para el modelo exacto; usa NVIDIA solo si Lenovo no ofrece uno más apropiado.
3. Conecta el portátil a corriente y deja ventilación libre durante los renders.
4. Comprueba `nvidia-smi` (la herramienta está disponible en el equipo) y el espacio libre en Configuración → Sistema → Almacenamiento.
5. Git y Cursor ya están en el equipo. No reinstalarlos.
6. Este proyecto está dentro de OneDrive. Antes de renders largos, conviene mover medios, cachés y proyectos de Resolve a una carpeta local que no se sincronice, o mover todo el proyecto fuera de OneDrive para que `.venv` y los medios no se suban continuamente.

## 1. Instalar uv

Abre PowerShell nuevo y ejecuta:

```powershell
winget install --id astral-sh.uv -e
```

Cierra y vuelve a abrir PowerShell para que cargue el `PATH` actualizado. Comprueba:

```powershell
uv --version
```

## 2. Crear el entorno reproducible

En PowerShell, entra a la carpeta de producción Manim del curso Matemáticas Aplicadas I. Si sigues trabajando en esta carpeta:

```powershell
Set-Location "$HOME\OneDrive\Documentos\ChatGPT\aplicadas\Matematicas_Aplicadas_I\02_Recursos_digitales\Videos\Produccion_Manim"
```

Instala una versión de Python dedicada al proyecto y sincroniza sus dependencias:

```powershell
uv python install 3.13
uv python pin 3.13
uv sync
```

`uv sync` crea `.venv` y `uv.lock`. No actives Conda ni ejecutes `pip install` globalmente. Comprueba las herramientas del entorno:

```powershell
uv run python --version
uv run manim --version
uv run python -c "import numpy, scipy, sympy, matplotlib, pandas; print('Bibliotecas listas')"
```

## 3. Abrir el proyecto en Cursor

```powershell
cursor .
```

Instala las extensiones **Python**, **Pylance** y **Jupyter** (Microsoft). En Cursor, elige el intérprete del proyecto: `.venv\Scripts\python.exe`. La extensión LaTeX Workshop solo hace falta si también vas a editar documentos `.tex`.

## 4. Configurar Git

Git ya está instalado y el repositorio ya existe. Configura tu identidad una sola vez, reemplazando los valores de ejemplo:

```powershell
git config --global user.name "Tu nombre"
git config --global user.email "tu-correo"
git status
```

Guarda código, guiones, storyboards, fichas, datos pequeños y licencias. No añadas a Git renders, WAV, cachés ni proxies.

## 5. Instalar LaTeX para fórmulas

1. Descarga el **Basic MiKTeX Installer** desde [miktex.org/download](https://miktex.org/download) e instálalo para tu usuario.
2. Abre **MiKTeX Console** y aplica las actualizaciones.
3. En Settings → General, permite la instalación de paquetes faltantes (**Ask me** o **Always install missing packages on-the-fly**).
4. Cierra y abre PowerShell. Verifica:

```powershell
latex --version
```

Manim puede renderizar texto normal sin LaTeX, pero la escena de prueba usa `MathTex`, así que este paso hace falta para ella.

## 6. Instalar FFmpeg para el flujo audiovisual

Manim Community reciente usa PyAV y puede renderizar sin instalar FFmpeg como comando aparte. Para extraer fotogramas, recortar y convertir medios, sí nos conviene tenerlo en el sistema. La página de FFmpeg enlaza compilaciones de Windows; usa la compilación **essentials** de Gyan o una fuente equivalente reconocida.

Si Winget ofrece el paquete en tu equipo:

```powershell
winget install --id Gyan.FFmpeg.Essentials -e
```

Cierra y abre PowerShell y verifica:

```powershell
ffmpeg -version
ffprobe -version
```

## 7. Renderizar la escena técnica

Primero revisa el estado de Manim:

```powershell
uv run manim checkhealth
```

El chequeo puede preguntar al final si quieres renderizar otra escena de muestra. La lista de salud puede aprobarse y luego ese prompt adicional cancelarse si no hay respuesta; el render de aceptación explícito es el comando siguiente.

Luego renderiza la escena de ejes, parábola y fórmulas:

```powershell
uv run manim -pql videos/V000_piloto/escenas/escena_01.py PrimeraIdea
```

`-pql` genera una vista previa pequeña y la abre. El archivo se guarda bajo `media/`, excluido de Git. La previsualización completa es nuestra primera puerta de calidad.

## 8. Instalar audio y edición

1. Instala [Audacity](https://www.audacityteam.org/download/) para limpiar narración y exportar el maestro WAV.
2. Descarga DaVinci Resolve gratuito desde [Blackmagic Design](https://www.blackmagicdesign.com/products/davinciresolve). La página oficial solicita datos de contacto y dirección antes de liberar el instalador; rellénalos directamente tú. Después importa una escena y un WAV, crea una línea de tiempo 1920 × 1080 a 30 fps y exporta un MP4 H.264 con audio AAC.
3. Guarda el proyecto de Resolve y los medios originales; saca cachés/proxies del repositorio y de OneDrive.

## 9. Añadir después, solo si el piloto lo necesita

- **Voz sintética local:** el proyecto declara `kokoro-onnx` y `soundfile` en el extra opcional `voz`. Para preparar un equipo nuevo, ejecuta `uv sync --locked --extra voz`, descarga el ONNX y el paquete de voces enlazados en `docs/voz_sintetica.md`, y corre `uv run --extra voz python tools/generar_pruebas_voz.py`. No se requiere cuenta ni se envía el guion a un servicio externo.
- **Narración V000:** la voz elegida es `em_alex`. Ejecuta `.\.venv\Scripts\python.exe tools\generar_narracion_v000.py` para obtener WAV por párrafo/escena, una pista maestra, `timing.json` y SRT.
- **manim-voiceover:** evaluar cuando elijamos voz y decidamos cómo sincronizar cada fragmento; no es requisito para generar WAV con Kokoro.
- **Inkscape:** para ilustraciones vectoriales de un video nivel A.
- **Blender:** solo para una escena 3D concreta.
- **Node.js + Motion Canvas:** solo después de hacer la comparación Manim + SVG vs. Motion Canvas indicada en el plan.

## 10. Cierre del piloto

Antes de producir en serie: elegir tema y curso; completar `videos/V000_piloto/ficha.md`; validar guion y fuentes; aprobar storyboard; renderizar una escena corta; revisar matemática, legibilidad, audio y sincronía; después exportar MP4 y subtítulos y archivar fuentes/licencias.
