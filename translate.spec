# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['translate.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    # numba/llvmlite (pandas' optional JIT), pandas, scipy (only via pandas) and PIL
    # (only via openpyxl/pygments guarded image formatters) are unused by GalTransl.
    excludes=['torch', 'onnxruntime', 'PyQt-Fluent-Widgets','PyQt5','numba','llvmlite','pandas','scipy','PIL'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='translate',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='translate',
)
