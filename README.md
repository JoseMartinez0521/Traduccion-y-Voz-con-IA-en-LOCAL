# Traduccion y Voz con IA en LOCAL

[![es](https://img.shields.io/badge/Idioma-Espa%C3%B1ol-red?style=flat-square)](README.md)
[![en](https://img.shields.io/badge/Language-English-blue?style=flat-square)](README_EN.md)

---

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/)
[![ONNX](https://img.shields.io/badge/ONNX-Runtime-005CED?style=for-the-badge&logo=onnx&logoColor=white)](https://onnxruntime.ai/)

[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat-square&logo=windows&logoColor=white)](/)
[![macOS](https://img.shields.io/badge/macOS-000000?style=flat-square&logo=apple&logoColor=white)](/)
[![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)](/)
[![Status](https://img.shields.io/badge/Status-Alpha-orange?style=flat-square)](/)

---

<p align="center">
  <img src="images/preview.jpg" alt="Vista previa de la aplicación" width="800">
</p>

## Tabla de Contenidos

- [Descripcion](#descripcion)
- [Modelos de IA](#modelos-de-ia)
  - [Kokoro-82M (Text-to-Speech)](#kokoro-82m-text-to-speech)
  - [NLLB-200 (Traduccion)](#nllb-200-traduccion)
- [Caracteristicas](#caracteristicas)
- [Tecnologias](#tecnologias)
- [Requisitos](#requisitos)
- [Instalacion](#instalacion)
- [Uso](#uso)
- [Arquitectura](#arquitectura)

---

## Descripcion

Aplicacion de escritorio que convierte documentos (PDF, Word, TXT) y texto en voz humana de alta calidad utilizando inteligencia artificial de ultima generacion. A diferencia de servicios en la nube, **todo el procesamiento ocurre en tu ordenador**, garantizando privacidad total y sin costes recurrentes.


| Caracteristica | Servicios Cloud                        | Este Proyecto                     |
| -------------- | -------------------------------------- | --------------------------------- |
| Privacidad     | Tus datos viajan a servidores externos | 100% local, offline               |
| Coste          | Suscripciones mensuales                | Gratis para siempre               |
| Limites        | Caracteres/minutos limitados           | Sin limites                       |
| Velocidad      | Depende de tu conexion                 | Instantaneo                       |
| Calidad        | Premium                                | Premium (comparable a ElevenLabs) |

---

## Modelos de IA

Integra dos modelos de inteligencia artificial de codigo abierto que se ejecutan completamente en local:

### Kokoro-82M (Text-to-Speech)

<img src="https://img.shields.io/badge/Parametros-82M-blue?style=flat-square" /> <img src="https://img.shields.io/badge/Formato-ONNX-005CED?style=flat-square" /> <img src="https://img.shields.io/badge/Ejecucion-CPU%20%2F%20GPU-green?style=flat-square" />

**Kokoro-82M** es un modelo de sintesis de voz neuronal desarrollado por [Hexgrad](https://github.com/hexgrad/kokoro). A pesar de su tamano compacto (82 millones de parametros), produce voces extraordinariamente naturales que rivalizan con servicios comerciales.

**Caracteristicas tecnicas:**
- **Arquitectura:** Modelo de difusion basado en StyleTTS2
- **Formato:** ONNX optimizado para inferencia rapida
- **Voces:** +50 voces preentrenadas en multiples idiomas
- **Idiomas soportados:** Espanol, Ingles (US/UK), Frances, Italiano, Japones, Portugues, Chino
- **Rendimiento:** ~10x tiempo real en CPU moderna, ~50x en GPU

**Como funciona:**
1. El texto se convierte en fonemas usando eSpeak NG
2. Los fonemas pasan por el modelo neuronal que predice caracteristicas acusticas
3. Un vocoder genera la forma de onda de audio final
4. El resultado es voz natural con entonacion y ritmo humanos

---

### NLLB-200 (Traduccion)

<img src="https://img.shields.io/badge/Parametros-600M-blue?style=flat-square" /> <img src="https://img.shields.io/badge/Idiomas-200+-purple?style=flat-square" /> <img src="https://img.shields.io/badge/Desarrollador-Meta%20AI-0668E1?style=flat-square" />

**NLLB-200** (No Language Left Behind) es un modelo de traduccion desarrollado por Meta AI Research, disenado para traducir entre 200 idiomas con alta calidad.

**Caracteristicas tecnicas:**
- **Arquitectura:** Transformer encoder-decoder (Seq2Seq)
- **Version utilizada:** `nllb-200-distilled-600M` (version optimizada)
- **Capacidad:** Traduce directamente entre cualquier par de idiomas sin pasar por ingles
- **Contexto:** Hasta 512 tokens por segmento con division inteligente para textos largos

**Flujo de traduccion:**
1. El texto se divide en chunks respetando oraciones completas
2. Cada chunk se tokeniza con SentencePiece
3. El modelo genera la traduccion token por token
4. Los chunks traducidos se reunifican preservando la estructura original

---

## Caracteristicas

### Gestion de Biblioteca
- **Persistencia automatica** - Guarda tu progreso y reanuda donde lo dejaste
- **Renombrar sesiones** - Organiza tu biblioteca con nombres personalizados
- **Descarga inteligente** - Exporta el audio completo en formato WAV

### Motor de Audio
- **Streaming fluido** - Sistema de doble reproductor sin pausas entre fragmentos
- **Conversion continua** - Procesa documentos completos en segundo plano
- **Buffer inteligente** - Retroalimentacion en tiempo real del progreso

### Voces Premium
- **+50 voces neuronales** - Masculinas y femeninas en 7 idiomas
- **Voz por defecto optimizada** - "Em Alex" para espanol
- **Velocidad ajustable** - Control fino de la velocidad de lectura

### Traduccion Integrada
- **Espanol <-> Ingles** - Traduccion bidireccional de alta calidad
- **Carga bajo demanda** - El modelo solo se carga cuando se necesita
- **Textos largos** - Division inteligente para documentos extensos

---

## Tecnologias

### Backend

| Tecnologia                                                                                                           | Uso                              |
| -------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)                  | Lenguaje principal               |
| ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)                     | Servidor web y API REST          |
| ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)               | Framework de deep learning       |
| ![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white)                        | Runtime de inferencia optimizado |
| ![Transformers](https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black) | Modelos de Hugging Face          |

### Procesamiento

| Libreria        | Funcion                               |
| --------------- | ------------------------------------- |
| `kokoro-onnx`   | Wrapper del modelo Kokoro TTS         |
| `soundfile`     | Lectura/escritura de audio WAV        |
| `pydub`         | Procesamiento y manipulacion de audio |
| `pymupdf`       | Extraccion de texto de PDFs           |
| `python-docx`   | Procesamiento de documentos Word      |
| `sentencepiece` | Tokenizacion para NLLB                |

### Frontend

| Tecnologia                                                                                                      | Uso                     |
| --------------------------------------------------------------------------------------------------------------- | ----------------------- |
| ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)                | Estructura              |
| ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)                   | Estilos (Glassmorphism) |
| ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) | Logica del cliente      |

---

## Requisitos

### Software

- **Python 3.10+** (compatible hasta 3.13)
- **eSpeak NG** - Motor de fonemas requerido por Kokoro

| Sistema                   | Instalacion                                                                                                        |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Windows**               | [Descargar instalador](https://github.com/espeak-ng/espeak-ng/releases) → Instalar en `C:\Program Files\eSpeak NG` |
| **macOS**                 | `brew install espeak-ng`                                                                                           |
| **Linux (Debian/Ubuntu)** | `sudo apt install espeak-ng`                                                                                       |
| **Linux (Fedora)**        | `sudo dnf install espeak-ng`                                                                                       |
| **Linux (Arch)**          | `sudo pacman -S espeak-ng`                                                                                         |

### Hardware (Recomendado)

| Componente | Minimo       | Recomendado                          |
| ---------- | ------------ | ------------------------------------ |
| RAM        | 4 GB         | 8+ GB                                |
| CPU        | 4 nucleos    | 8+ nucleos                           |
| GPU        | No requerida | CUDA compatible (acelera traduccion) |
| Disco      | 5 GB libres  | 10 GB libres                         |

---

## Instalacion

### 1. Clonar el repositorio

```bash
git clone https://github.com/AlvaroQ/TranslationAndVoiceLocally.git
cd TranslationAndVoiceLocally
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# Activar entorno:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Descargar modelos de Kokoro

Descarga los siguientes archivos y colocalo en la raiz del proyecto:

| Archivo            | Tamano  | Enlace                                                    |
| ------------------ | ------- | --------------------------------------------------------- |
| `kokoro-v1.0.onnx` | ~330 MB | [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) |
| `voices-v1.0.bin`  | ~330 MB | [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) |

> **Nota:** El modelo NLLB se descarga automaticamente la primera vez que uses la traduccion (~2.4 GB).

### 5. Verificar eSpeak NG

- **Windows:** Asegurate de que eSpeak NG esta instalado en `C:\Program Files\eSpeak NG`
- **macOS/Linux:** La aplicacion detecta automaticamente la instalacion

---

## Uso

### Iniciar la aplicacion

**Windows:** Doble clic en `lanzar_app.bat` o desde terminal:
```bash
python app.py
```

**macOS/Linux:** Desde terminal:
```bash
python app.py
```

### Acceder a la interfaz

Abre tu navegador en: **http://127.0.0.1:5000**

### Flujo basico

1. **Cargar documento** - Arrastra un PDF, Word o TXT, o pega texto directamente
2. **Seleccionar voz** - Elige entre las voces disponibles y ajusta la velocidad
3. **Iniciar lectura** - Presiona play y disfruta del streaming de audio
4. **Descargar** - Cuando termine la conversion, descarga el audio completo en WAV

---

## Arquitectura

```
TranslationAndVoiceLocally/
├── app.py              # Servidor Flask - API REST
├── manager.py          # Motor de procesamiento por lotes
├── processor.py        # Extraccion de texto y segmentacion
├── translator.py       # Integracion con NLLB-200
├── templates/
│   └── index.html      # Interfaz web (Glassmorphism UI)
├── projects/           # Biblioteca de lecturas guardadas
├── uploads/            # Archivos temporales
├── kokoro-v1.0.onnx    # Modelo TTS (descargar)
├── voices-v1.0.bin     # Voces preentrenadas (descargar)
└── requirements.txt    # Dependencias Python
```

### Diagrama de flujo

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Usuario   │────>│   Frontend   │────>│  Flask API  │
│  (Browser)  │<────│  (HTML/JS)   │<────│  (Python)   │
└─────────────┘     └──────────────┘     └──────┬──────┘
                                                │
                    ┌───────────────────────────┼───────────────────────────┐
                    │                           │                           │
              ┌─────▼─────┐             ┌───────▼───────┐           ┌───────▼───────┐
              │ Processor │             │    Manager    │           │  Translator   │
              │ (Texto)   │             │   (Kokoro)    │           │   (NLLB)      │
              └───────────┘             └───────────────┘           └───────────────┘
```

---

## Licencia

Este proyecto esta bajo la licencia MIT. Los modelos Kokoro y NLLB tienen sus propias licencias (Apache 2.0).

---

<p align="center">
  <strong>Hecho con IA que respeta tu privacidad</strong><br>
  <sub>100% Local | 100% Gratuito | 100% Tuyo</sub>
</p>

---

<p align="center">
  <a href="https://www.buymeacoffee.com/alvaroqp" target="_blank">
    <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me A Coffee" style="height: auto !important;width: auto !important;">
  </a>
</p>