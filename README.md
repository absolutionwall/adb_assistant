# ADB Assistant

A portable ADB/Fastboot assistant with GUI, language selector, and help integration.

## Overview

ADB Assistant is a desktop application for managing Android devices via ADB and Fastboot. It features:

- **Graphical interface** built with Tkinter
- **Portable executable** that bundles ADB/Fastboot binaries
- **Language selector** (Spanish/English) with UI reconstruction
- **Process cleanup** on exit (terminates active adb/fastboot subprocesses)
- **Help system** with Perplexity AI integration
- **Tooltips** with brief descriptions for all controls

## Características principales

- Interfaz gráfica con pestañas: Devices, ADB, Fastboot, Console
- **Selector de idioma**: Cambia entre Español e Inglés, reconstruye la UI con textos traducidos
- **Cierre limpio**: Al cerrar la aplicación, se terminan cualquier proceso adb/fastboot en ejecución
- **Binarios embebidos**: El ejecutable `.exe` incluye adb.exe, fastboot.exe, AdbWinApi.dll, AdbWinUsbApi.dll y los extrae automáticamente al primer inicio a `%LOCALAPPDATA%\ADB_Assistant\tools\`
- **Icono personalizado**: `icon.ico` en el ejecutable y la ventana
- **Ayuda interactiva**: Botón "?" en cada pestaña; al hacer clic entra en modo ayuda y cualquier elemento clickeado abre Perplexity AI con un prompt específico sobre ese botón/campo
- **Tooltips**: Al pasar el mouse sobre un botón, aparece una ventana con una descripción breve de su función

## Portable executable

El archivo `dist/ADB_Assistant.exe` puede ejecutarse en cualquier PC Windows sin necesidad de instalar nada adicional. En el primer arranque, los binarios necesarios se extraen automáticamente a la carpeta de configuración del usuario.

## Build from source

```bash
pyinstaller ADB_Assistant.spec
```

El generador crea `dist/ADB_Assistant.exe` y los archivos temporales en `build/`.

## English

### Overview

ADB Assistant is a portable desktop application for managing Android devices via ADB and Fastboot commands. It features:

- Graphical interface built with Tkinter and ttk
- Language selector (Spanish/English) that rebuilds the UI with translated texts
- Process cleanup on exit (terminates active adb/fastboot subprocesses)
- Embedded binaries: The `.exe` includes adb.exe, fastboot.exe, AdbWinApi.dll, AdbWinUsbApi.dll and extracts them automatically on first run to `%LOCALAPPDATA%\ADB_Assistant\tools\`
- Custom icon: `icon.ico` in the executable and the window
- Interactive help system: "?" button in each tab; clicking it enters help mode, and any element clicked opens Perplexity AI with a specific prompt about that button/field
- Tooltips: Hover over any button to see a brief description of its function

### Key features

- Tabs: Devices, ADB, Fastboot, Console
- **Language selector**: Switch between Spanish and English, UI rebuilds with translated texts
- **Clean exit**: When closing the app, any running adb/fastboot processes are terminated
- **Embedded binaries**: The `.exe` includes all necessary binaries; first run extracts them to `%LOCALAPPDATA%\ADB_Assistant\tools\`
- **Custom icon**: `icon.ico` in the executable and window
- **Interactive help**: "?" button in each tab; clicking it enters help mode, and clicking any button/field opens Perplexity AI with a detailed explanation about that specific element
- **Tooltips**: Hover over any button to see a brief description of its function

### How to build from source

```bash
pyinstaller ADB_Assistant.spec
```

This creates `dist/ADB_Assistant.exe` and build artifacts in `build/`.

### Help system

The help system works in two modes:

1. **Tooltips**: Hover over any button to see a brief description of its function.
2. **Interactive help**: Click the "?" button in any tab to enter "help mode". The cursor changes to a question mark. Then click any button or field in the app, and Perplexity AI will open with a detailed explanation specific to that element.

The prompts sent to Perplexity are customized for each UI element (buttons, fields, labels) and cover common ADB/Fastboot operations like installing APKs, flashing partitions, unlocking bootloader, running shell commands, etc.

## Installation

No installation required for the portable version. Just run `dist/ADB_Assistant.exe`. For development:

1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt` (if applicable)
3. Run: `python -m app.gui`
4. To build the executable: `pyinstaller ADB_Assistant.spec`

## License

This project is licensed under the MIT License. See the LICENSE file for details.