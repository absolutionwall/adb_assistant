import threading
import time
import sys
import webbrowser
from pathlib import Path

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# importaciones compatibles con PyInstaller (bundle) y modo desarrollo
try:
    from app.config import load_config
    from app.adb import AdbTool
    from app.fastboot import FastbootTool, COMMON_PARTITIONS
except ImportError:
    from .config import load_config
    from .adb import AdbTool
    from .fastboot import FastbootTool, COMMON_PARTITIONS

# --- internacionalización ---
_I18N = {
    "es": {
        "title": "Asistente ADB",
        "refresh": "Refrescar dispositivos",
        "adb_tab": "ADB",
        "fastboot_tab": "Fastboot",
        "console_tab": "Consola",
        "devices": "Dispositivos",
        "adb": "ADB",
        "fastboot": "Fastboot",
        "app": "Aplicaciones",
        "files": "Transferencia de archivos",
        "system": "Sistema",
        "console": "Consola",
        "install": "Instalar APK",
        "uninstall": "Desinstalar",
        "packages": "Listar paquetes instalados",
        "choose_apk": "Selecciona o escribe la ruta de un APK válido.",
        "choose_file": "Selecciona el archivo local.",
        "choose_dest": "Escribe la ruta de destino en el dispositivo.",
        "browse": "Examinar...",
        "push": "Enviar (push)",
        "pull": "Recibir (pull)",
        "screencap": "Capturar pantalla",
        "reboot": "Reiniciar dispositivo",
        "recovery": "Reiniciar en recuperación",
        "bootloader": "Reiniciar en bootloader",
        "shell": "Shell personalizado",
        "shell_all": "Ejecutar (todos los dispositivos)",
        "list_packages": "Cargar",
        "flash": "Flashear partición",
        "erase": "Borrar partición",
        "unlock": "Desbloquear bootloader",
        "lock": "Bloquear bootloader",
        "unlock_critical": "Desbloquear crítico",
        "lock_critical": "Bloquear crítico",
        "getvar": "Consultar",
        "variable": "Variable",
        "boot": "Boot",
        "kernel": "Kernel para boot",
        "choose_image": "Selecciona la imagen de partición",
        "confirm_erase": "¿Estás seguro de borrar la partición '{part}'?",
        "confirm_unlock": "Desbloquear el bootloader permite flashear particiones relacionadas con el bootloader.",
        "confirm_lock": "Bloquear el bootloader impedirá flashear las particiones relacionadas con el bootloader.",
        "no_device_adb": "No hay dispositivo ADB seleccionado.",
        "no_device_fb": "No hay dispositivo Fastboot seleccionado.",
        "invalid_apk": "Selecciona o escribe la ruta de un APK válido.",
        "invalid_pkg": "Escribe el nombre del paquete (ej. com.example.app).",
        "invalid_part": "Selecciona una partición válida.",
        "invalid_kernel": "Selecciona el archivo del kernel.",
        "invalid_cmd": "Escribe el comando a ejecutar.",
        "invalid_remote": "Escribe la ruta del archivo en el dispositivo.",
        "invalid_local": "Escribe la ruta local de destino.",
        "install_done": "Instalación completada",
        "uninstall_done": "Desinstalación completada",
        "connect": "Conectar",
        "disconnect": "Desconectar",
        "poll_interval": "Intervalo de polling (ms)",
        "device_adb": "Dispositivo ADB:",
        "device_fastboot": "Dispositivo Fastboot:",
        "apk_to_install": "APK a instalar:",
        "uninstall_label": "Paquete a desinstalar:",
        "keep_data": "Conservar datos",
        "local_file": "Archivo local:",
        "device_dest": "Destino en el dispositivo:",
        "device_file": "Archivo en el dispositivo:",
        "local_dest": "Archivo local de destino:",
        "take_screenshot": "Capturar pantalla",
        "reboot_device": "Reiniciar dispositivo",
        "recovery_title": "Reiniciar en recuperación",
        "bootloader_title": "Reiniciar en bootloader",
        "custom_shell": "Shell personalizado",
        "run_shell": "Ejecutar",
        "shell_all_title": "Ejecutar (todos los dispositivos)",
        "packages_frame": "Paquetes instalados",
        "flash_title": "Flashear partición",
        "erase_title": "Borrar partición",
        "bootloader_frame": "Bootloader",
        "unlock_title": "Desbloquear bootloader",
        "lock_title": "Bloquear bootloader",
        "unlock_critical_title": "Desbloquear crítico",
        "lock_critical_title": "Bloquear crítico",
        "variables_frame": "Variables del bootloader",
        "getvar_title": "Consultar",
        "boot_frame": "Arranque",
        "kernel_label": "Kernel para boot:",
        "choose_image_title": "Selecciona la imagen de partición",
        "no_device_selected": "No hay dispositivo seleccionado.",
        "lang": "Idioma:",
        "cmd": "Comando:",
        "part": "Partición:",
        "image_file": "Archivo de imagen:",
        "bootloader_frame": "Bootloader",
        "variables_frame": "Variables del bootloader",
        "getvar_title": "Consultar",
        "boot_frame": "Arranque",
    },
    "en": {
        "title": "ADB Assistant",
        "refresh": "Refresh devices",
        "adb_tab": "ADB",
        "fastboot_tab": "Fastboot",
        "console_tab": "Console",
        "devices": "Devices",
        "adb": "ADB",
        "fastboot": "Fastboot",
        "app": "Applications",
        "files": "Files",
        "system": "System",
        "console": "Console",
        "install": "Install APK",
        "uninstall": "Uninstall",
        "packages": "List installed packages",
        "choose_apk": "Select or enter a valid APK path.",
        "choose_file": "Select the local file.",
        "choose_dest": "Enter the destination path on the device.",
        "browse": "Examine...",
        "push": "Push",
        "pull": "Pull",
        "screencap": "Take screenshot",
        "reboot": "Reboot device",
        "recovery": "Reboot to recovery",
        "bootloader": "Reboot to bootloader",
        "shell": "Custom shell",
        "shell_all": "Run on all devices",
        "list_packages": "Load",
        "flash": "Flash partition",
        "erase": "Erase partition",
        "unlock": "Unlock bootloader",
        "lock": "Lock bootloader",
        "unlock_critical": "Unlock critical",
        "lock_critical": "Lock critical",
        "getvar": "Get variable",
        "variable": "Variable",
        "boot": "Boot",
        "kernel": "Kernel image",
        "choose_image": "Select partition image",
        "confirm_erase": "Are you sure you want to erase partition '{part}'?",
        "confirm_unlock": "Unlocking the bootloader allows flashing bootloader-related partitions.",
        "confirm_lock": "Locking the bootloader will prevent flashing bootloader-related partitions.",
        "no_device_adb": "No ADB device selected.",
        "no_device_fb": "No Fastboot device selected.",
        "invalid_apk": "Please select or enter a valid APK path.",
        "invalid_pkg": "Enter the package name (e.g. com.example.app).",
        "invalid_part": "Select a valid partition.",
        "invalid_kernel": "Select a kernel file.",
        "invalid_cmd": "Enter a command to execute.",
        "invalid_remote": "Enter the remote file path on the device.",
        "invalid_local": "Enter the local destination path.",
        "install_done": "Installation completed",
        "uninstall_done": "Uninstallation completed",
        "connect": "Connect",
        "disconnect": "Disconnect",
        "poll_interval": "Poll interval (ms)",
        "device_adb": "ADB device:",
        "device_fastboot": "Fastboot device:",
        "apk_to_install": "APK to install:",
        "uninstall_label": "Package to uninstall:",
        "keep_data": "Keep data",
        "local_file": "Local file:",
        "device_dest": "Destination on the device:",
        "device_file": "Device file:",
        "local_dest": "Local destination:",
        "take_screenshot": "Take screenshot",
        "reboot_device": "Reboot device",
        "recovery_title": "Reboot to recovery",
        "bootloader_title": "Reboot to bootloader",
        "custom_shell": "Custom shell",
        "run_shell": "Run",
        "shell_all_title": "Run on all devices",
        "packages_frame": "Installed packages",
        "flash_title": "Flash partition",
        "erase_title": "Erase partition",
        "bootloader_frame": "Bootloader",
        "unlock_title": "Unlock bootloader",
        "lock_title": "Lock bootloader",
        "unlock_critical_title": "Unlock critical",
        "lock_critical_title": "Lock critical",
        "variables_frame": "Bootloader variables",
        "getvar_title": "Get variable",
        "boot_frame": "Boot",
        "kernel_label": "Kernel image:",
        "choose_image_title": "Select partition image",
"no_device_selected": "No device selected.",
         "estado": "State",
         "lang": "Language:",
        "cmd": "Command:",
        "part": "Partition:",
        "image_file": "Image file:",
    },
}


def _icon_path():
    # ruta al icono compatible con desarrollo y bundle PyInstaller
    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    else:
        base = Path(__file__).resolve().parents[1]
    p = base / "icon.ico"
    return str(p) if p.is_file() else ""


# Descripciones breves para los tooltips (por cada acción de la app)
_DESCRIPTIONS = {
    "Refrescar dispositivos": "Actualizar la lista de dispositivos conectados",
    "Examinar...": "Abrir el explorador de archivos",
    "Instalar APK": "Instalar una aplicación APK en el dispositivo seleccionado",
    "Desinstalar": "Eliminar una aplicación del dispositivo",
    "Cargar": "Cargar la lista de paquetes instalados",
    "Enviar (push)": "Transferir un archivo desde el PC al dispositivo",
    "Recibir (pull)": "Transferir un archivo desde el dispositivo a la PC",
    "Capturar pantalla": "Tomar una captura de pantalla del dispositivo",
    "Reiniciar dispositivo": "Reiniciar el dispositivo Android",
    "Reiniciar en recuperación": "Reiniciar el dispositivo en modo recovery",
    "Reiniciar en bootloader": "Reiniciar el dispositivo en modo bootloader",
    "Ejecutar": "Ejecutar un comando shell en el dispositivo seleccionado",
    "Ejecutar (todos los dispositivos)": "Ejecutar el comando en todos los dispositivos conectados",
    "Flashear partición": "Grabar una imagen en una partición del dispositivo",
    "Borrar partición": "Eliminar el contenido de una partición",
    "Desbloquear bootloader": "Desbloquear el bootloader del dispositivo",
    "Bloquear bootloader": "Bloquear el bootloader del dispositivo",
    "Desbloquear crítico": "Desbloquear el bootloader de forma crítica",
    "Bloquear crítico": "Bloquear el bootloader de forma crítica",
    "Consultar": "Consultar una variable del bootloader",
    "Boot": "Arrancar el dispositivo con un kernel específico",
    "Selecciona el archivo local": "Elegir un archivo en tu computadora",
    "No hay dispositivo ADB seleccionado": "Selecciona un dispositivo en la tabla de dispositivos",
    "No hay dispositivo Fastboot seleccionado": "Selecciona un dispositivo Fastboot en la tabla",
    "No hay dispositivo seleccionado": "No hay ningún dispositivo seleccionado",
    "Ayuda": "Abrir Perplexity AI para obtener ayuda sobre esta función",
    # inglés
    "Refresh devices": "Update the list of connected devices",
    "Examine...": "Open the file explorer",
    "Install APK": "Install an APK application on the selected device",
    "Uninstall": "Remove an application from the device",
    "Load": "Load the list of installed packages",
    "Push": "Transfer a file from the PC to the device",
    "Pull": "Transfer a file from the device to the PC",
    "Take screenshot": "Take a screenshot of the device",
    "Reboot device": "Restart the Android device",
    "Reboot to recovery": "Restart the device in recovery mode",
    "Reboot to bootloader": "Restart the device in bootloader mode",
    "Run": "Run a shell command on the selected device",
    "Run on all devices": "Run the command on all connected devices",
    "Flash partition": "Write an image to a device partition",
    "Erase partition": "Delete the content of a partition",
    "Unlock bootloader": "Unlock the device bootloader",
    "Lock bootloader": "Lock the device bootloader",
    "Unlock critical": "Unlock the bootloader critically",
    "Lock critical": "Lock the bootloader critically",
    "Get variable": "Query a bootloader variable",
    "Boot": "Boot the device with a specific kernel",
    "Help": "Open Perplexity AI for help about this function",
}


# Prompts específicos para Perplexity por cada elemento de la UI
# La clave es el texto del botón/campo (como aparece en la UI)
_HELP_PROMPTS = {
    # Dispositivos
    "Refrescar dispositivos": "How to list connected Android devices with ADB and Fastboot, and what do the different device states mean (device, unauthorized, offline, fastboot)?",
    "Refresh devices": "How to list connected Android devices with ADB and Fastboot, and what do the different device states mean (device, unauthorized, offline, fastboot)?",

    # ADB - Aplicaciones
    "Instalar APK": "How to install an APK on Android using ADB: adb install [-r] [-d] [-g] <apk>. What do the flags -r (replace), -d (downgrade), -g (grant permissions) do?",
    "Install APK": "How to install an APK on Android using ADB: adb install [-r] [-d] [-g] <apk>. What do the flags -r (replace), -d (downgrade), -g (grant permissions) do?",
    "Desinstalar": "How to uninstall an Android app with ADB: adb uninstall [-k] <package>. What does -k (keep data) do? How to find the package name?",
    "Uninstall": "How to uninstall an Android app with ADB: adb uninstall [-k] <package>. What does -k (keep data) do? How to find the package name?",
    "Cargar": "How to list installed packages on Android with ADB: adb shell pm list packages [-f] [-d] [-e] [-s] [-3] [-i] [-u] [--user <USER_ID>] [FILTER]. What do the filters mean?",
    "Load": "How to list installed packages on Android with ADB: adb shell pm list packages [-f] [-d] [-e] [-s] [-3] [-i] [-u] [--user <USER_ID>] [FILTER]. What do the filters mean?",

    # ADB - Archivos
    "Enviar (push)": "How to push files to Android device with ADB: adb push <local> <remote>. What paths are valid for <remote>? How to push multiple files?",
    "Push": "How to push files to Android device with ADB: adb push <local> <remote>. What paths are valid for <remote>? How to push multiple files?",
    "Recibir (pull)": "How to pull files from Android device with ADB: adb pull <remote> [<local>]. How to pull directories? What permissions are needed?",
    "Pull": "How to pull files from Android device with ADB: adb pull <remote> [<local>]. How to pull directories? What permissions are needed?",

    # ADB - Sistema
    "Capturar pantalla": "How to take a screenshot on Android via ADB: adb shell screencap -p. How to save it to a file on the PC? Difference between screencap and screenrecord.",
    "Take screenshot": "How to take a screenshot on Android via ADB: adb shell screencap -p. How to save it to a file on the PC? Difference between screencap and screenrecord.",
    "Reiniciar dispositivo": "How to reboot Android device with ADB: adb reboot [recovery|bootloader|fastboot|edl]. What are the different boot modes and when to use each?",
    "Reboot device": "How to reboot Android device with ADB: adb reboot [recovery|bootloader|fastboot|edl]. What are the different boot modes and when to use each?",
    "Reiniciar en recuperación": "What is Android recovery mode, how to boot into it with ADB (adb reboot recovery), and what operations can be performed there (factory reset, apply update, wipe cache).",
    "Reboot to recovery": "What is Android recovery mode, how to boot into it with ADB (adb reboot recovery), and what operations can be performed there (factory reset, apply update, wipe cache).",
    "Reiniciar en bootloader": "What is Android bootloader/fastboot mode, how to boot into it with ADB (adb reboot bootloader), and what operations require unlocked bootloader.",
    "Reboot to bootloader": "What is Android bootloader/fastboot mode, how to boot into it with ADB (adb reboot bootloader), and what operations require unlocked bootloader.",

    # ADB - Shell
    "Ejecutar": "How to run shell commands on Android via ADB: adb shell <command>. Common commands: ls, ps, top, dumpsys, pm, am, settings, logcat. How to run as root (adb root).",
    "Run": "How to run shell commands on Android via ADB: adb shell <command>. Common commands: ls, ps, top, dumpsys, pm, am, settings, logcat. How to run as root (adb root).",
    "Ejecutar (todos los dispositivos)": "How to run the same ADB command on multiple connected devices simultaneously. Using adb -s <serial> for targeting specific devices.",
    "Run on all devices": "How to run the same ADB command on multiple connected devices simultaneously. Using adb -s <serial> for targeting specific devices.",

    # Fastboot - Flashear
    "Flashear partición": "How to flash a partition image with fastboot: fastboot flash <partition> <file.img>. Common partitions: boot, recovery, dtbo, vbmeta, system, vendor, super. What is dynamic partitioning (super)?",
    "Flash partition": "How to flash a partition image with fastboot: fastboot flash <partition> <file.img>. Common partitions: boot, recovery, dtbo, vbmeta, system, vendor, super. What is dynamic partitioning (super)?",
    "Borrar partición": "How to erase a partition with fastboot: fastboot erase <partition>. What does it do? Which partitions are safe to erase? Difference between erase and format.",
    "Erase partition": "How to erase a partition with fastboot: fastboot erase <partition>. What does it do? Which partitions are safe to erase? Difference between erase and format.",

    # Fastboot - Bootloader
    "Desbloquear bootloader": "How to unlock Android bootloader with fastboot: fastboot flashing unlock (or fastboot oem unlock). What are the risks? Data wipe? How to check unlock status (fastboot getvar unlocked).",
    "Unlock bootloader": "How to unlock Android bootloader with fastboot: fastboot flashing unlock (or fastboot oem unlock). What are the risks? Data wipe? How to check unlock status (fastboot getvar unlocked).",
    "Bloquear bootloader": "How to lock Android bootloader with fastboot: fastboot flashing lock. What does it prevent? Can you lock after custom images? How to verify locked status.",
    "Lock bootloader": "How to lock Android bootloader with fastboot: fastboot flashing lock. What does it prevent? Can you lock after custom images? How to verify locked status.",
    "Desbloquear crítico": "What is critical unlock (fastboot flashing unlock_critical)? Difference from regular unlock. When is it needed (e.g., for boot partition)? Risks.",
    "Unlock critical": "What is critical unlock (fastboot flashing unlock_critical)? Difference from regular unlock. When is it needed (e.g., for boot partition)? Risks.",
    "Bloquear crítico": "What is critical lock (fastboot flashing lock_critical)? When to use it. Relation to critical unlock.",
    "Lock critical": "What is critical lock (fastboot flashing lock_critical)? When to use it. Relation to critical unlock.",

    # Fastboot - Variables
    "Consultar": "How to query bootloader variables with fastboot: fastboot getvar <variable>. Common variables: version, unlocked, secure, product, variant, max-download-size, partition-type:<name>. What do they mean?",
    "Get variable": "How to query bootloader variables with fastboot: fastboot getvar <variable>. Common variables: version, unlocked, secure, product, variant, max-download-size, partition-type:<name>. What do they mean?",

    # Fastboot - Boot
    "Boot": "How to boot a kernel image temporarily with fastboot: fastboot boot <kernel.img> [<ramdisk.img>]. What is the difference between boot and flash boot? Use cases for testing kernels.",
    "Boot": "How to boot a kernel image temporarily with fastboot: fastboot boot <kernel.img> [<ramdisk.img>]. What is the difference between boot and flash boot? Use cases for testing kernels.",

    # Campo "Examinar..." / "Browse..."
    "Examinar...": "How to select a local file for ADB/Fastboot operations (APK to install, image to flash, file to push). File dialog behavior.",
    "Examine...": "How to select a local file for ADB/Fastboot operations (APK to install, image to flash, file to push). File dialog behavior.",

    # Campos de entrada
    "Selecciona o escribe la ruta de un APK válido": "Path to an APK file for installation. Can be absolute or relative. Must have .apk extension.",
    "Select or enter a valid APK path": "Path to an APK file for installation. Can be absolute or relative. Must have .apk extension.",
    "Escribe el nombre del paquete (ej. com.example.app)": "Android package name format (reverse domain notation). How to find package names with 'adb shell pm list packages'.",
    "Enter the package name (e.g. com.example.app)": "Android package name format (reverse domain notation). How to find package names with 'adb shell pm list packages'.",
    "Selecciona una partición válida": "Common Android partition names: boot, recovery, dtbo, vbmeta, system, vendor, product, super, cache, userdata. What each partition contains.",
    "Select a valid partition": "Common Android partition names: boot, recovery, dtbo, vbmeta, system, vendor, product, super, cache, userdata. What each partition contains.",
    "Selecciona el archivo de imagen": "Partition image file formats: .img, .bin. How to obtain stock images. Difference between sparse and raw images.",
    "Select partition image": "Partition image file formats: .img, .bin. How to obtain stock images. Difference between sparse and raw images.",
    "Selecciona el archivo local": "Local file path to push to device. Can be any file type. Size limitations?",
    "Select the local file": "Local file path to push to device. Can be any file type. Size limitations?",
    "Escribe la ruta de destino en el dispositivo": "Destination path on Android device for push. Common locations: /sdcard/, /data/local/tmp/, /storage/emulated/0/. Permissions needed.",
    "Enter the destination path on the device": "Destination path on Android device for push. Common locations: /sdcard/, /data/local/tmp/, /storage/emulated/0/. Permissions needed.",
    "Escribe la ruta del archivo en el dispositivo": "Remote file path on Android device to pull. How to find file paths with 'adb shell ls'.",
    "Enter the remote file path on the device": "Remote file path on Android device to pull. How to find file paths with 'adb shell ls'.",
    "Escribe la ruta local de destino": "Local destination path on PC for pulled files. Default is current directory.",
    "Enter the local destination path": "Local destination path on PC for pulled files. Default is current directory.",
    "Escribe el comando a ejecutar": "Shell command to execute on device. Examples: 'ls /sdcard', 'dumpsys battery', 'pm list packages', 'am start -n com.pkg/.Activity'.",
    "Enter a command to execute": "Shell command to execute on device. Examples: 'ls /sdcard', 'dumpsys battery', 'pm list packages', 'am start -n com.pkg/.Activity'.",
    "Selecciona el archivo del kernel": "Kernel image file for fastboot boot. Format: zImage, Image, Image.gz, Image.lz4. Must match device architecture (arm64).",
    "Select a kernel file": "Kernel image file for fastboot boot. Format: zImage, Image, Image.gz, Image.lz4. Must match device architecture (arm64).",
    "Variable": "Bootloader variable name to query. Examples: version, unlocked, secure, product, max-download-size, slot-count, current-slot.",
    "Variable": "Bootloader variable name to query. Examples: version, unlocked, secure, product, max-download-size, slot-count, current-slot.",
    "Kernel para boot": "Kernel image path for fastboot boot command. Temporary boot (does not flash). Useful for testing custom kernels.",
    "Kernel image": "Kernel image path for fastboot boot command. Temporary boot (does not flash). Useful for testing custom kernels.",

    # Botón de ayuda
    "Ayuda": "Click the '?' button to enter help mode, then click any button or field to get detailed Perplexity AI explanation about that specific element.",
    "Help": "Click the '?' button to enter help mode, then click any button or field to get detailed Perplexity AI explanation about that specific element.",
}


class Tooltip:
    """Muestra una ventana con una descripción al hacer hover sobre un widget."""

    def __init__(self, widget, button_text):
        self.widget = widget
        # buscar descripción en el diccionario, si no existe usar el texto del botón
        self.text = _DESCRIPTIONS.get(button_text, button_text)
        self.tipwindow = None
        widget.bind("<Enter>", self._show)
        widget.bind("<Leave>", self._hide)

    def _show(self, event=None):
        if self.tipwindow or not self.text:
            return
        try:
            x = self.widget.winfo_rootx() + self.widget.winfo_width() + 8
            y = self.widget.winfo_rooty() + 10
            self.tipwindow = tw = tk.Toplevel(self.widget)
            tw.wm_overrideredirect(True)
            tw.wm_geometry(f"+{x}+{y}")
            tk.Label(tw, text=self.text, justify="left",
                     background="#ffffe0", relief="solid", borderwidth=1,
                     padx=4, pady=2).pack()
        except Exception:
            pass

    def _hide(self, event=None):
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None


class MainApp:
    def __init__(self, root):
        self.root = root
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        # título e icono de la ventana
        self.t = _I18N["es"]
        self.root.title(self.t["title"])
        icon = _icon_path()
        if icon:
            try:
                self.root.iconbitmap(icon)
            except Exception:
                pass

        self.config = load_config()
        self.adb_tool = AdbTool(self.config["adb_path"])
        self.fastboot_tool = FastbootTool(self.config["fastboot_path"])

        # dispositivos detectados
        self.adb_devices = []  # [(serial, state)]
        self.fb_devices = []   # [serial]

        # variables de UI
        self.adb_device_var = tk.StringVar()
        self.fb_device_var = tk.StringVar()
        self.apk_var = tk.StringVar()
        self.replace_var = tk.BooleanVar(value=True)
        self.pkg_var = tk.StringVar()
        self.keep_data_var = tk.BooleanVar(value=False)
        self.push_local_var = tk.StringVar()
        self.push_remote_var = tk.StringVar()
        self.pull_remote_var = tk.StringVar()
        self.pull_local_var = tk.StringVar()
        self.shell_var = tk.StringVar()
        self.fb_part_var = tk.StringVar(value=COMMON_PARTITIONS[0])
        self.fb_file_var = tk.StringVar()
        self.fb_del_var = tk.StringVar(value=COMMON_PARTITIONS[0])
        self.fb_getvar_var = tk.StringVar(value="version")
        self.kernel_var = tk.StringVar()

        # nuevo: selector de idioma
        self.lang_var = tk.StringVar(value="es")

        self.packages_listbox = None
        self.console_text = None
        self.log_lines = []

        # modo ayuda
        self.help_mode = False
        self._help_widgets = {}  # widget -> prompt key

        # configurar cierre limpio
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)

        self._build_ui()
        self.refresh_devices()

    def _open_perplexity(self, query):
        """Abre el navegador con Perplexity respondiendo la consulta."""
        try:
            from urllib.parse import quote_plus
            webbrowser.open(f"https://perplexity.ai/?q={quote_plus(query)}")
        except Exception:
            pass

    def _prompt_for(self, text):
        """Devuelve el prompt de Perplexity para un texto de botón/campo."""
        return _HELP_PROMPTS.get(text, f"What does '{text}' do in ADB Assistant?")

    def _start_help_mode(self):
        """Activa el modo ayuda: el siguiente click en un elemento abre Perplexity con su ayuda."""
        self.help_mode = True
        self._log("Modo ayuda: haga clic en cualquier botón o campo para ver su explicación en Perplexity.")
        # cursor de ayuda
        self.root.config(cursor="question_arrow")

    def _exit_help_mode(self):
        """Desactiva el modo ayuda."""
        self.help_mode = False
        self.root.config(cursor="")

    def _on_help_click(self, event):
        """Handler global de clic: si estamos en modo ayuda, abre Perplexity para el widget clickeado."""
        if not self.help_mode:
            return
        widget = event.widget
        # buscar prompt para este widget (o ancestros)
        prompt = None
        w = widget
        while w is not None:
            if w in self._help_widgets:
                prompt = self._help_widgets[w]
                break
            w = w.master if hasattr(w, 'master') else None
        if prompt:
            self._open_perplexity(prompt)
            self._exit_help_mode()

    def _add_tooltip_and_help(self, widget, text):
        """Añade tooltip al widget y lo registra para el modo ayuda."""
        Tooltip(widget, text)
        # registrar widget con su prompt
        prompt = self._prompt_for(text)
        self._help_widgets[widget] = prompt
        # bind click para modo ayuda
        widget.bind("<Button-1>", self._on_help_click, add="+")

    def _help_button(self, parent, side="right", padx=4, pady=4):
        """Crea un botón '?' que activa el modo ayuda y lo empaqueta."""
        btn = ttk.Button(parent, text="?", width=2, command=self._start_help_mode)
        self._add_tooltip_and_help(btn, "Ayuda")
        btn.pack(side=side, padx=padx, pady=pady)
        return btn

    def _apply_tooltips(self, container):
        """Añade tooltip y registra para modo ayuda a todos los botones/entries/comboboxes (recursivo)."""
        for child in container.winfo_children():
            try:
                if isinstance(child, tk.Toplevel):
                    continue
            except Exception:
                pass
            # tipos de widget que pueden tener ayuda
            if isinstance(child, (ttk.Button, ttk.Entry, ttk.Combobox, ttk.Checkbutton)):
                text = child.cget("text") if isinstance(child, (ttk.Button, ttk.Checkbutton)) else ""
                if not text:
                    # para entries/comboboxes usar el label asociado o placeholder
                    pass
                if text:
                    self._add_tooltip_and_help(child, text)
            # también procesar frames para sus hijos
            try:
                self._apply_tooltips(child)
            except Exception:
                pass

    # ------------------------------------------------------------------ UI

    def _build_ui(self):
        top = ttk.Frame(self.root)
        top.pack(fill="x", padx=8, pady=6)
        ttk.Label(top, text=self.t["title"]).pack(side="left")
        refresh_btn = ttk.Button(top, text=self.t["refresh"], command=self.refresh_devices)
        refresh_btn.pack(side="left", padx=6)
        self._add_tooltip_and_help(refresh_btn, self.t["refresh"])
        self.auto_refresh_var = tk.BooleanVar(value=self.config.get("auto_refresh", True))
        ttk.Checkbutton(top, text=self.t["poll_interval"], variable=self.auto_refresh_var).pack(side="left", padx=6)

        ttk.Separator(top, orient="vertical").pack(side="left", padx=8, fill="y")
        ttk.Label(top, text=self.t["lang"]).pack(side="left", padx=(4, 2))
        self.lang_combo = ttk.Combobox(top, textvariable=self.lang_var, state="readonly", width=10)
        self.lang_combo["values"] = ["Español", "English"]
        self.lang_combo.current(0 if self.lang_var.get() == "es" else 1)
        self.lang_combo.pack(side="left", padx=(0, 0))
        self.lang_combo.bind("<<ComboboxSelected>>", self._on_lang_change)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=6)

        dtab = ttk.Frame(self.notebook)
        atab = ttk.Frame(self.notebook)
        ftab = ttk.Frame(self.notebook)
        ctab = ttk.Frame(self.notebook)

        self.notebook.add(dtab, text=self.t["devices"])
        self.notebook.add(atab, text=self.t["adb_tab"])
        self.notebook.add(ftab, text=self.t["fastboot_tab"])
        self.notebook.add(ctab, text=self.t["console_tab"])

        self._build_devices_tab(dtab)
        self._build_adb_tab(atab)
        self._build_fastboot_tab(ftab)
        self._build_console_tab(ctab)

        # aplicar tooltips a todos los botones
        self._apply_tooltips(self.root)

        if self.auto_refresh_var.get():
            self._schedule_poll()

    def _on_lang_change(self, _event=None):
        name = self.lang_combo.get()
        code = "es" if name == "Español" else "en"
        self.lang_var.set(code)
        self.set_language(code)

    def set_language(self, lang):
        self.lang_var.set(lang)
        self.lang_combo.current(0 if lang == "es" else 1)
        self.t = _I18N.get(lang, _I18N["es"])
        self.root.title(self.t["title"])

        # reconstruir pestañas con nuevos textos
        self.notebook.destroy()
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=6)

        dtab = ttk.Frame(self.notebook)
        atab = ttk.Frame(self.notebook)
        ftab = ttk.Frame(self.notebook)
        ctab = ttk.Frame(self.notebook)

        self.notebook.add(dtab, text=self.t["devices"])
        self.notebook.add(atab, text=self.t["adb_tab"])
        self.notebook.add(ftab, text=self.t["fastboot_tab"])
        self.notebook.add(ctab, text=self.t["console_tab"])

        self._build_devices_tab(dtab)
        self._build_adb_tab(atab)
        self._build_fastboot_tab(ftab)
        self._build_console_tab(ctab)
        self._apply_tooltips(self.root)

    # ------------------------------------------------------- pestaña dispositivos

    def _build_devices_tab(self, parent):
        cols = ("serial", "adb", "fastboot", "estado")
        self.devices_tree = ttk.Treeview(parent, columns=cols, show="headings", height=12)
        self.devices_tree.heading("serial", text=self.t["devices"])
        self.devices_tree.heading("adb", text=self.t["adb"])
        self.devices_tree.heading("fastboot", text=self.t["fastboot"])
        self.devices_tree.heading("estado", text=self.t["estado"] if "estado" in self.t else "Estado")
        self.devices_tree.column("serial", width=140)
        self.devices_tree.column("adb", width=90)
        self.devices_tree.column("fastboot", width=90)
        self.devices_tree.column("estado", width=90)
        sb = ttk.Scrollbar(parent, orient="vertical", command=self.devices_tree.yview)
        self.devices_tree.configure(yscrollcommand=sb.set)
        self.devices_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        ttk.Button(parent, text=self.t["refresh"], command=self.refresh_devices).pack(pady=4)
        self._help_button(parent)

    # ------------------------------------------------------- pestaña ADB

    def _build_adb_tab(self, parent):
        p = ttk.Frame(parent)
        p.pack(fill="both", expand=True, padx=4, pady=4)

        dev_row = ttk.Frame(p)
        dev_row.pack(fill="x", padx=8)
        ttk.Label(dev_row, text=self.t["device_adb"]).pack(side="left")
        self.adb_device_combo = ttk.Combobox(dev_row, textvariable=self.adb_device_var, state="readonly")
        self.adb_device_combo.pack(side="left", padx=4)

        f1 = ttk.LabelFrame(parent, text=self.t["app"])
        f1.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f1)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["apk_to_install"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.apk_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(r, text=self.t["browse"], command=self._choose_adb_file).pack(side="left", padx=4)
        ttk.Checkbutton(r, text=self.t["keep_data"], variable=self.replace_var).pack(side="left", padx=8)
        r = ttk.Frame(f1)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["uninstall_label"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.pkg_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Checkbutton(r, text=self.t["keep_data"], variable=self.keep_data_var).pack(side="left", padx=8)
        btns = ttk.Frame(f1)
        btns.pack(pady=4)
        ttk.Button(btns, text=self.t["install"], command=self.cmd_install).pack(side="left")
        ttk.Button(btns, text=self.t["uninstall"], command=self.cmd_uninstall).pack(side="left", padx=6)
        ttk.Button(btns, text=self.t["list_packages"], command=self.cmd_list_packages).pack(side="left")

        f2 = ttk.LabelFrame(parent, text=self.t["files"])
        f2.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f2)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["local_file"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.push_local_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(r, text=self.t["browse"], command=self._choose_push_file).pack(side="left", padx=4)
        ttk.Button(f2, text=self.t["push"], command=self.cmd_push).pack(pady=2, padx=8)
        r = ttk.Frame(f2)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["device_dest"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.push_remote_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        r = ttk.Frame(f2)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["device_file"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.pull_remote_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        r = ttk.Frame(f2)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["local_dest"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.pull_local_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(f2, text=self.t["pull"], command=self.cmd_pull).pack(pady=2, padx=8)

        f3 = ttk.LabelFrame(parent, text=self.t["system"])
        f3.pack(fill="x", expand=True, padx=8, pady=4)
        btns = ttk.Frame(f3)
        btns.pack(pady=4)
        ttk.Button(btns, text=self.t["take_screenshot"], command=self.cmd_screencap).pack(side="left")
        ttk.Button(btns, text=self.t["reboot_device"], command=lambda: self.cmd_reboot(None)).pack(side="left", padx=6)
        ttk.Button(btns, text=self.t["recovery_title"], command=lambda: self.cmd_reboot("recovery")).pack(side="left", padx=6)
        ttk.Button(btns, text=self.t["bootloader_title"], command=lambda: self.cmd_reboot("bootloader")).pack(side="left", padx=6)

        f4 = ttk.LabelFrame(parent, text=self.t["custom_shell"])
        f4.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f4)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["cmd"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.shell_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(r, text=self.t["run_shell"], command=self.cmd_shell).pack(side="left", padx=6)
        ttk.Button(r, text=self.t["shell_all_title"], command=self.cmd_shell_all).pack(side="left")

        f5 = ttk.LabelFrame(parent, text=self.t["packages_frame"])
        f5.pack(fill="both", expand=True, padx=8, pady=4)
        self.packages_listbox = tk.Listbox(f5, height=8)
        self.packages_listbox.pack(side="left", fill="both", expand=True, padx=8, pady=4)
        ttk.Button(f5, text=self.t["list_packages"], command=self.cmd_list_packages).pack(side="right", padx=4)
        self._help_button(parent)

    # ------------------------------------------------------- pestaña Fastboot

    def _build_fastboot_tab(self, parent):
        p = ttk.Frame(parent)
        p.pack(fill="both", expand=True, padx=4, pady=4)
        dev_row = ttk.Frame(p)
        dev_row.pack(fill="x", padx=8)
        ttk.Label(dev_row, text=self.t["device_fastboot"]).pack(side="left")
        self.fb_device_combo = ttk.Combobox(dev_row, textvariable=self.fb_device_var, state="readonly")
        self.fb_device_combo.pack(side="left", padx=4)

        f1 = ttk.LabelFrame(p, text=self.t["flash"])
        f1.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f1)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["part"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.fb_part_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        r = ttk.Frame(f1)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["image_file"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.fb_file_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(r, text=self.t["browse"], command=self._choose_fb_file).pack(side="left", padx=4)
        ttk.Button(f1, text=self.t["flash"], command=self.cmd_flash).pack(pady=4, padx=8)

        f2 = ttk.LabelFrame(p, text=self.t["erase"])
        f2.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f2)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["part"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.fb_del_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(f2, text=self.t["erase"], command=self.cmd_erase).pack(pady=4, padx=8)

        f3 = ttk.LabelFrame(p, text=self.t["bootloader_frame"])
        f3.pack(fill="x", expand=True, padx=8, pady=4)
        btns = ttk.Frame(f3)
        btns.pack(pady=4)
        ttk.Button(btns, text=self.t["unlock"], command=self.cmd_unlock).pack(side="left")
        ttk.Button(btns, text=self.t["lock"], command=self.cmd_lock).pack(side="left", padx=6)
        ttk.Button(btns, text=self.t["unlock_critical"], command=lambda: self.run_task("fastboot unlock_critical", lambda: self.fastboot_tool.unlock_critical(), on_done=self._simple_done)).pack(side="left", padx=6)
        ttk.Button(btns, text=self.t["lock_critical"], command=lambda: self.run_task("fastboot lock_critical", lambda: self.fastboot_tool.lock_critical(), on_done=self._simple_done)).pack(side="left", padx=6)

        f4 = ttk.LabelFrame(p, text=self.t["variables_frame"])
        f4.pack(fill="x", expand=True, padx=8, pady=4)
        r = ttk.Frame(f4)
        r.pack(fill="x", padx=8)
        ttk.Label(r, text=self.t["variable"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.fb_getvar_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(f4, text=self.t["getvar_title"], command=self.cmd_getvar).pack(pady=4, padx=8)

        f5 = ttk.LabelFrame(p, text=self.t["boot_frame"])
        f5.pack(fill="x", expand=True, padx=8, pady=4)
        btns = ttk.Frame(f5)
        btns.pack(pady=4)
        ttk.Button(btns, text=self.t["reboot"], command=lambda: self.cmd_fb_reboot(None)).pack(side="left")
        ttk.Button(btns, text=self.t["bootloader_title"], command=lambda: self.cmd_fb_reboot("bootloader")).pack(side="left", padx=6)
        r = ttk.Frame(f5)
        r.pack(fill="x", padx=8, pady=2)
        ttk.Label(r, text=self.t["kernel_label"], width=22).pack(side="left")
        e = ttk.Entry(r, textvariable=self.kernel_var)
        e.pack(side="left", padx=4, fill="x", expand=True)
        ttk.Button(f5, text=self.t["boot"], command=self.cmd_boot).pack(pady=4, padx=8)
        self._help_button(p)

    # ------------------------------------------------------- pestaña Consola

    def _build_console_tab(self, parent):
        self.console_text = tk.Text(parent, height=20, state="disabled", wrap="word")
        sb = ttk.Scrollbar(parent, orient="vertical", command=self.console_text.yview)
        self.console_text.configure(yscrollcommand=sb.set)
        self.console_text.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self._log("ADB Assistant iniciada. Las operaciones se ejecutan en hilos separados.")
        self._help_button(parent)

    # ------------------------------------------------------- helpers de UI

    def _log(self, msg):
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{ts}] {msg}"
        self.log_lines.append(line)
        if self.console_text is not None:
            self.console_text.configure(state="normal")
            self.console_text.insert("end", line + "\n")
            self.console_text.see("end")
            self.console_text.configure(state="disabled")

    def _selected_adb_serial(self):
        s = self.adb_device_var.get()
        if s:
            return s
        return self.adb_devices[0][0] if self.adb_devices else None

    def _selected_fb_serial(self):
        s = self.fb_device_var.get()
        if s:
            return s
        return self.fb_devices[0] if self.fb_devices else None

    # ------------------------------------------------------- ejecución en hilo

    def run_task(self, label, func, *args, on_done=None):
        def target():
            try:
                res = func(*args)
            except Exception as exc:
                self.root.after(0, lambda: self._finish(label, ("ERROR", str(exc), ""), on_done))
                return
            self.root.after(0, lambda: self._finish(label, res, on_done))

        t = threading.Thread(target=target, daemon=True)
        t.start()

    def _finish(self, label, res, on_done=None):
        rc, out, err = res
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        text = (out or err or "").strip()
        if rc == 0:
            self._log(f"{label}: OK (rc=0)" + (f" | {text}" if text else ""))
        else:
            self._log(f"{label}: ERROR (rc={rc})" + (f" | {text}" if text else ""))
        if on_done is not None:
            self.root.after(0, lambda: on_done(res))

    def _simple_done(self, res):
        pass

    # ------------------------------------------------------- comandos ADB

    def cmd_install(self):
        apk = self.apk_var.get()
        if not apk or not Path(apk).is_file():
            messagebox.showwarning("Error", "Selecciona o escribe la ruta de un APK válido.")
            return

        def func():
            return self.adb_tool.install(apk, serial=self._selected_adb_serial(), replace=self.replace_var.get())

        self.run_task("adb install", func, on_done=self._install_done)

    def _install_done(self, res):
        rc, out, err = res
        self._log(f"Instalación completada (rc={rc}): {(out or err or '').strip()}")
        if rc == 0:
            messagebox.showinfo("Instalación", (out or err or "Sin salida").strip())

    def cmd_uninstall(self):
        pkg = self.pkg_var.get()
        if not pkg:
            messagebox.showwarning("Error", "Escribe el nombre del paquete (ej. com.example.app).")
            return

        def func():
            return self.adb_tool.uninstall(pkg, serial=self._selected_adb_serial(), keep_data=self.keep_data_var.get())

        self.run_task("adb uninstall", func, on_done=self._simple_done)

    def cmd_list_packages(self):
        serial = self._selected_adb_serial()

        def func():
            pkgs = self.adb_tool.packages(serial)
            return (0, "\n".join(pkgs), "")

        self.run_task("adb packages", func, on_done=self._packages_done)

    def _packages_done(self, res):
        self.packages_listbox.delete(0, tk.END)
        rc, out, err = res
        text = (out or err).strip()
        if text:
            for pkg in text.splitlines():
                self.packages_listbox.insert(tk.END, pkg.strip())

    def cmd_push(self):
        local = self.push_local_var.get()
        remote = self.push_remote_var.get()
        if not local or not Path(local).is_file():
            messagebox.showwarning("Error", "Selecciona el archivo local.")
            return
        if not remote:
            messagebox.showwarning("Error", "Escribe la ruta de destino en el dispositivo.")
            return

        def func():
            return self.adb_tool.push(local, remote, serial=self._selected_adb_serial())

        self.run_task("adb push", func, on_done=self._simple_done)

    def cmd_pull(self):
        remote = self.pull_remote_var.get()
        local = self.pull_local_var.get()
        if not remote:
            messagebox.showwarning("Error", "Escribe la ruta del archivo en el dispositivo.")
            return
        if not local:
            messagebox.showwarning("Error", "Escribe la ruta local de destino.")
            return

        def func():
            return self.adb_tool.pull(remote, local, serial=self._selected_adb_serial())

        self.run_task("adb pull", func, on_done=self._simple_done)

    def cmd_reboot(self, mode):
        def func():
            return self.adb_tool.reboot(serial=self._selected_adb_serial(), mode=mode)

        self.run_task(f"adb reboot ({mode or 'normal'})", func, on_done=self._simple_done)

    def cmd_screencap(self):
        save = "adb_screenshot.png"
        rc, out, err = self.adb_tool.screencap(serial=self._selected_adb_serial(), save_path=save)
        if rc == 0:
            self._log(f"Pantallazo guardado en {save}")
            messagebox.showinfo("Pantallazo", f"Pantallazo guardado en:\n{save}")
        else:
            self._log(f"Error capturando pantalla: {(out or err or '').strip()}")

    def cmd_shell(self):
        cmd = self.shell_var.get()
        if not cmd:
            messagebox.showwarning("Error", "Escribe el comando a ejecutar.")
            return
        serial = self._selected_adb_serial()

        def func():
            return self.adb_tool.shell(cmd, serial=serial)

        self.run_task("adb shell", func, on_done=self._simple_done)

    def cmd_shell_all(self):
        cmd = self.shell_var.get()
        if not cmd:
            messagebox.showwarning("Error", "Escribe el comando a ejecutar.")
            return

        def func():
            outs = []
            for s, _ in self.adb_devices:
                rc, out, err = self.adb_tool.shell(cmd, serial=s)
                outs.append(f"[{s}] rc={rc}: {(out or err or '').strip()}")
            return (0, "\n".join(outs), "")

        self.run_task("adb shell (todos los dispositivos)", func, on_done=self._simple_done)

    # ------------------------------------------------------- comandos Fastboot

    def cmd_flash(self):
        part = self.fb_part_var.get()
        file = self.fb_file_var.get()
        if not Path(file).is_file():
            messagebox.showwarning("Error", "Selecciona el archivo de imagen.")
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.flash(part, file, serial=serial)

        self.run_task(f"fastboot flash {part}", func, on_done=self._simple_done)

    def cmd_erase(self):
        part = self.fb_del_var.get()
        if part not in COMMON_PARTITIONS:
            messagebox.showwarning("Error", "Selecciona una partición válida.")
            return
        if not messagebox.askyesno("Confirmar", f"Borrar la partición '{part}' eliminará su contenido."):
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.erase(part, serial=serial)

        self.run_task(f"fastboot erase {part}", func, on_done=self._simple_done)

    def cmd_unlock(self):
        if not messagebox.askyesno("Confirmar", "Desbloquear el bootloader permite flashear particiones relacionadas con el bootloader."):
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.unlock(serial=serial)

        self.run_task("fastboot unlock", func, on_done=self._simple_done)

    def cmd_lock(self):
        if not messagebox.askyesno("Confirmar", "Bloquear el bootloader impedirá flashear las particiones relacionadas con el bootloader."):
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.lock(serial=serial)

        self.run_task("fastboot lock", func, on_done=self._simple_done)

    def cmd_getvar(self):
        var = self.fb_getvar_var.get()
        if not var:
            messagebox.showwarning("Error", "Escribe el nombre de la variable (ej. version).")
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.getvar(var, serial=serial)

        self.run_task(f"fastboot getvar {var}", func, on_done=self._simple_done)

    def cmd_fb_reboot(self, mode):
        def func():
            return self.fastboot_tool.reboot(serial=self._selected_fb_serial(), mode=mode)

        self.run_task(f"fastboot reboot ({mode or 'normal'})", func, on_done=self._simple_done)

    def cmd_boot(self):
        kernel = self.kernel_var.get()
        if not Path(kernel).is_file():
            messagebox.showwarning("Error", "Selecciona el archivo del kernel.")
            return
        serial = self._selected_fb_serial()

        def func():
            return self.fastboot_tool.boot(kernel, serial=serial)

        self.run_task("fastboot boot", func, on_done=self._simple_done)

    # ------------------------------------------------------- diálogos y archivos

    def _choose_adb_file(self):
        path = filedialog.askopenfilename(title="Selecciona un APK", filetypes=[("APK", "*.apk")])
        if path:
            self.apk_var.set(path)

    def _choose_push_file(self):
        path = filedialog.askopenfilename(title="Selecciona el archivo local")
        if path:
            self.push_local_var.set(path)

    def _choose_fb_file(self):
        path = filedialog.askopenfilename(title="Selecciona la imagen de partición")
        if path:
            self.fb_file_var.set(path)

    # ------------------------------------------------------- refresh de dispositivos

    def refresh_devices(self):
        try:
            adb_devs = self.adb_tool.devices()
        except Exception as e:
            self._log(f"Error al listar dispositivos adb: {e}")
            adb_devs = []
        try:
            fb_devs = self.fastboot_tool.devices()
        except Exception as e:
            self._log(f"Error al listar dispositivos fastboot: {e}")
            fb_devs = []

        self.adb_devices = adb_devs
        self.fb_devices = fb_devs

        adb_serials = {s for s, _ in adb_devs}
        serials = sorted(adb_serials | set(fb_devs))
        state_by_serial = dict(adb_devs)

        for item in self.devices_tree.get_children():
            self.devices_tree.delete(item)
        for s in serials:
            in_adb = s in adb_serials
            in_fb = s in fb_devs
            state = state_by_serial.get(s, "fastboot") if in_adb else "fastboot"
            self.devices_tree.insert("", "end", values=(s, "Sí" if in_adb else "-", "Sí" if in_fb else "-", state))

        self._set_combo(self.adb_device_combo, sorted(adb_serials))
        self._set_combo(self.fb_device_combo, sorted(fb_devs))

    def _set_combo(self, combo, items):
        combo.delete(0, tk.END)
        for it in items:
            combo.insert(tk.END, it)
        if items:
            if combo.get() not in items:
                combo.set(items[0])

    # ------------------------------------------------------- polling

    def _schedule_poll(self):
        interval = self.config.get("poll_interval_ms", 5000)
        self.root.after(interval, self._poll_tick)

    def _poll_tick(self):
        if not self.auto_refresh_var.get():
            return
        self.refresh_devices()
        self._schedule_poll()

    def run(self):
        self.root.mainloop()

    def _on_closing(self):
        # detener procesos adb/fastboot lanzados por la app antes de cerrar
        try:
            self.adb_tool.kill_all()
            self.fastboot_tool.kill_all()
        except Exception:
            pass
        finally:
            self.root.destroy()


def main():
    root = tk.Tk()
    app = MainApp(root)
    app.run()


if __name__ == "__main__":
    main()
