# ADB Assistant

Asistente portátil ADB/Fastboot con interfaz gráfica, selector de idioma e integración con ayuda.

## Resumen

ADB Assistant es una aplicación de escritorio portátil para gestionar dispositivos Android vía ADB y Fastboot. Incluye:

- **Interfaz gráfica** construida con Tkinter
- **Selector de idioma** (Español/Inglés) que reconstruye la UI con textos traducidos
- **Limpieza de procesos** al salir (termina subprocessos adb/fastbook activos)
- **Binarios embebidos**: El ejecutable `.exe` incluye adb.exe, fastboot.exe, AdbWinApi.dll, AdbWinUsbApi.dll y los extrae automáticamente al primer inicio a `%LOCALAPPDATA%\ADB_Assistant\tools\`
- **Icono personalizado**: `icon.ico` en el ejecutable y la ventana
- **Sistema de ayuda interactivo**: Botón "?" en cada pestaña; al hacer clic entra en modo ayuda y cualquier elemento clickeado abre Perplexity AI con un prompt específico sobre ese botón/campo
- **Tooltips**: Al pasar el mouse sobre un botón, aparece una ventana con una descripción breve de su función

## Características principales

- Pestañas: Dispositivos, ADB, Fastboot, Console
- **Selector de idioma**: Cambia entre Español e Inglés, la UI se reconstruye con textos traducidos
- **Salida limpia**: Al cerrar la aplicación, se terminan cualquier proceso adb/fastbook en ejecución
- **Binarios embebidos**: El `.exe` incluye todos los binarios necesarios; la primera ejecución los extrae a `%LOCALAPPDATA%\ADB_Assistant\tools\`
- **Icono personalizado**: `icon.ico` en el ejecutable y la ventana
- **Ayuda interactiva**: Botón "?" en cada pestaña; al hacer clic entra en modo ayuda y al clicar cualquier botón o campo, Perplexity AI se abre con una explicación detallada sobre ese elemento en particular
- **Tooltips**: Al pasar el mouse sobre un botón, aparece una ventana con una descripción breve de su función

## Ejecutable portátil

El archivo `dist/ADB_Assistant.exe` puede ejecutarse en cualquier PC Windows sin necesidad de instalar nada adicional. En el primer arranque, los binarios necesarios se extraen automáticamente a la carpeta de configuración del usuario.

## Compilación desde el código fuente

```bash
pyinstaller ADB_Assistant.spec
```

El generador crea `dist/ADB_Assistant.exe` y los archivos temporales en `build/`.

## Sistema de ayuda

El sistema de ayuda funciona en dos modos:

1. **Tooltips**: Pasa el mouse sobre cualquier botón para ver una descripción breve de su función.
2. **Ayuda interactiva**: Haz clic en el botón "?" en cualquier pestaña para entrar en "modo ayuda". El cursor cambia a signo de interrogación. Luego haz clic en cualquier botón o campo de la aplicación, y Perplexity AI se abrirá con una explicación detallada específica para ese elemento.

Los prompts enviados a Perplexity están personalizados para cada elemento de la UI (botones, campos, etiquetas) y cubren operaciones comunes de ADB/Fastboot como la instalación de APKs, el flasheo de particiones, el desbloqueo del bootloader, la ejecución de comandos shell, etc.

## Instalación

No es necesaria instalación para la versión portátil. Solo ejecuta `dist/ADB_Assistant.exe`. Para desarrollo:

1. Clona este repositorio
2. Instala dependencias: `pip install -r requirements.txt` (si aplica)
3. Ejecuta: `python -m app.gui`
4. Para compilar el ejecutable: `pyinstaller ADB_Assistant.spec`

## Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo LICENSE para más detalles.