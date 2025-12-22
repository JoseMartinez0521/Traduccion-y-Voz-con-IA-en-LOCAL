# Local AI Translation and Voice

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
  <img src="images/preview.jpg" alt="Application preview" width="800">
</p>


## Table of Contents

- [Description](#description)
- [AI Models](#ai-models)
  - [Kokoro-82M (Text-to-Speech)](#kokoro-82m-text-to-speech)
  - [NLLB-200 (Translation)](#nllb-200-translation)
- [Features](#features)
- [Technologies](#technologies)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Architecture](#architecture)

---

## Description

Desktop application that converts documents (PDF, Word, TXT) and text into high-quality human voice using state-of-the-art artificial intelligence. Unlike cloud services, **all processing happens on your computer**, ensuring total privacy and no recurring costs.


| Feature | Cloud Services                        | This Project                       |
| ------- | ------------------------------------- | ---------------------------------- |
| Privacy | Your data travels to external servers | 100% local, offline                |
| Cost    | Monthly subscriptions                 | Free forever                       |
| Limits  | Limited characters/minutes            | No limits                          |
| Speed   | Depends on your connection            | Instant                            |
| Quality | Premium                               | Premium (comparable to ElevenLabs) |

---

## AI Models

Integrates two open-source artificial intelligence models that run completely locally:

### Kokoro-82M (Text-to-Speech)

<img src="https://img.shields.io/badge/Parameters-82M-blue?style=flat-square" /> <img src="https://img.shields.io/badge/Format-ONNX-005CED?style=flat-square" /> <img src="https://img.shields.io/badge/Execution-CPU%20%2F%20GPU-green?style=flat-square" />

**Kokoro-82M** is a neural speech synthesis model developed by [Hexgrad](https://github.com/hexgrad/kokoro). Despite its compact size (82 million parameters), it produces extraordinarily natural voices that rival commercial services.

**Technical features:**
- **Architecture:** Diffusion model based on StyleTTS2
- **Format:** ONNX optimized for fast inference
- **Voices:** +50 pre-trained voices in multiple languages
- **Supported languages:** Spanish, English (US/UK), French, Italian, Japanese, Portuguese, Chinese
- **Performance:** ~10x real-time on modern CPU, ~50x on GPU

**How it works:**
1. Text is converted to phonemes using eSpeak NG
2. Phonemes pass through the neural model that predicts acoustic features
3. A vocoder generates the final audio waveform
4. The result is natural voice with human intonation and rhythm

---

### NLLB-200 (Translation)

<img src="https://img.shields.io/badge/Parameters-600M-blue?style=flat-square" /> <img src="https://img.shields.io/badge/Languages-200+-purple?style=flat-square" /> <img src="https://img.shields.io/badge/Developer-Meta%20AI-0668E1?style=flat-square" />

**NLLB-200** (No Language Left Behind) is a translation model developed by Meta AI Research, designed to translate between 200 languages with high quality.

**Technical features:**
- **Architecture:** Transformer encoder-decoder (Seq2Seq)
- **Version used:** `nllb-200-distilled-600M` (optimized version)
- **Capability:** Translates directly between any language pair without going through English
- **Context:** Up to 512 tokens per segment with intelligent splitting for long texts

**Translation flow:**
1. Text is divided into chunks respecting complete sentences
2. Each chunk is tokenized with SentencePiece
3. The model generates the translation token by token
4. Translated chunks are reunified preserving the original structure

---

## Features

### Library Management
- **Automatic persistence** - Save your progress and resume where you left off
- **Rename sessions** - Organize your library with custom names
- **Smart download** - Export complete audio in WAV format

### Audio Engine
- **Smooth streaming** - Dual player system with no pauses between fragments
- **Continuous conversion** - Process complete documents in the background
- **Smart buffer** - Real-time progress feedback

### Premium Voices
- **+50 neural voices** - Male and female in 7 languages
- **Optimized default voice** - "Em Alex" for Spanish
- **Adjustable speed** - Fine control of reading speed

### Integrated Translation
- **Spanish <-> English** - High-quality bidirectional translation
- **On-demand loading** - Model only loads when needed
- **Long texts** - Smart splitting for extensive documents

---

## Technologies

### Backend

| Technology                                                                                                           | Use                         |
| -------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)                  | Main language               |
| ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)                     | Web server and REST API     |
| ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)               | Deep learning framework     |
| ![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white)                        | Optimized inference runtime |
| ![Transformers](https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black) | Hugging Face models         |

### Processing

| Library         | Function                          |
| --------------- | --------------------------------- |
| `kokoro-onnx`   | Kokoro TTS model wrapper          |
| `soundfile`     | WAV audio read/write              |
| `pydub`         | Audio processing and manipulation |
| `pymupdf`       | PDF text extraction               |
| `python-docx`   | Word document processing          |
| `sentencepiece` | NLLB tokenization                 |

### Frontend

| Technology                                                                                                      | Use                    |
| --------------------------------------------------------------------------------------------------------------- | ---------------------- |
| ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)                | Structure              |
| ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)                   | Styles (Glassmorphism) |
| ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) | Client logic           |

---

## Requirements

### Software

- **Python 3.10+** (compatible up to 3.13)
- **eSpeak NG** - Phoneme engine required by Kokoro

| System                    | Installation                                                                                                    |
| ------------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Windows**               | [Download installer](https://github.com/espeak-ng/espeak-ng/releases) → Install in `C:\Program Files\eSpeak NG` |
| **macOS**                 | `brew install espeak-ng`                                                                                        |
| **Linux (Debian/Ubuntu)** | `sudo apt install espeak-ng`                                                                                    |
| **Linux (Fedora)**        | `sudo dnf install espeak-ng`                                                                                    |
| **Linux (Arch)**          | `sudo pacman -S espeak-ng`                                                                                      |

### Hardware (Recommended)

| Component | Minimum      | Recommended                               |
| --------- | ------------ | ----------------------------------------- |
| RAM       | 4 GB         | 8+ GB                                     |
| CPU       | 4 cores      | 8+ cores                                  |
| GPU       | Not required | CUDA compatible (accelerates translation) |
| Disk      | 5 GB free    | 10 GB free                                |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AlvaroQ/TranslationAndVoiceLocally.git
cd TranslationAndVoiceLocally
```

### 2. Create virtual environment (recommended)

```bash
python -m venv venv

# Activate environment:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Kokoro models

Download the following files and place them in the project root:

| File               | Size    | Link                                                      |
| ------------------ | ------- | --------------------------------------------------------- |
| `kokoro-v1.0.onnx` | ~330 MB | [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) |
| `voices-v1.0.bin`  | ~330 MB | [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) |

> **Note:** The NLLB model downloads automatically the first time you use translation (~2.4 GB).

### 5. Verify eSpeak NG

- **Windows:** Make sure eSpeak NG is installed in `C:\Program Files\eSpeak NG`
- **macOS/Linux:** The application automatically detects the installation

---

## Usage

### Start the application

**Windows:** Double-click `lanzar_app.bat` or from terminal:
```bash
python app.py
```

**macOS/Linux:** From terminal:
```bash
python app.py
```

### Access the interface

Open your browser at: **http://127.0.0.1:5000**

### Basic flow

1. **Load document** - Drag a PDF, Word or TXT, or paste text directly
2. **Select voice** - Choose from available voices and adjust speed
3. **Start reading** - Press play and enjoy audio streaming
4. **Download** - When conversion finishes, download complete audio in WAV

---

## Architecture

```
TranslationAndVoiceLocally/
├── app.py              # Flask server - REST API
├── manager.py          # Batch processing engine
├── processor.py        # Text extraction and segmentation
├── translator.py       # NLLB-200 integration
├── templates/
│   └── index.html      # Web interface (Glassmorphism UI)
├── projects/           # Saved readings library
├── uploads/            # Temporary files
├── kokoro-v1.0.onnx    # TTS model (download)
├── voices-v1.0.bin     # Pre-trained voices (download)
└── requirements.txt    # Python dependencies
```

### Flow diagram

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│    User     │────>│   Frontend   │────>│  Flask API  │
│  (Browser)  │<────│  (HTML/JS)   │<────│  (Python)   │
└─────────────┘     └──────────────┘     └──────┬──────┘
                                               │
                   ┌───────────────────────────┼───────────────────────────┐
                   │                           │                           │
             ┌─────▼─────┐             ┌───────▼───────┐           ┌───────▼───────┐
             │ Processor │             │    Manager    │           │  Translator   │
             │  (Text)   │             │   (Kokoro)    │           │    (NLLB)     │
             └───────────┘             └───────────────┘           └───────────────┘
```

---

## License

This project is under the MIT license. Kokoro and NLLB models have their own licenses (Apache 2.0).

---

<p align="center">
  <strong>Made with AI that respects your privacy</strong><br>
  <sub>100% Local | 100% Free | 100% Yours</sub>
</p>

---

<p align="center">
  <a href="https://www.buymeacoffee.com/alvaroqp" target="_blank">
    <img src="https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png" alt="Buy Me A Coffee" style="height: auto !important;width: auto !important;">
  </a>
</p>
