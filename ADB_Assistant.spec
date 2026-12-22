# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

a = Analysis(
    ["app/main.py"],
    pathex=[],
    binaries=[
        ("adb.exe", "."),
        ("fastboot.exe", "."),
        ("AdbWinApi.dll", "."),
        ("AdbWinUsbApi.dll", "."),
    ],
    datas=[("icon.ico", ".")],
    hiddenimports=["app.config", "app.adb", "app.fastboot", "app.gui"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="ADB_Assistant",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="icon.ico",
)