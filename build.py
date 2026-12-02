"""Construir el paquete del sistema actual, sin incluir el código fuente."""
from pathlib import Path
import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import zipfile

root = Path(__file__).resolve().parent
os.chdir(root)
subprocess.run([sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean',
                '--name', 'LaRebelionDeRobert', '--onedir', '--windowed',
                '--add-data', f'assets{os.pathsep}assets', 'launcher.py'], check=True)
folder = root / 'dist' / 'LaRebelionDeRobert'
shutil.copy2(root / 'LEEME_JUGADOR.txt', folder / 'LEEME.txt')
platform = 'Windows' if sys.platform == 'win32' else 'Linux'
release = root / 'release'
release.mkdir(exist_ok=True)
name = f'LaRebelionDeRobert-{platform}-x64'
if platform == 'Windows':
    archive = release / (name + '.zip')
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for file in folder.rglob('*'):
            if file.is_file(): z.write(file, file.relative_to(folder.parent))
else:
    (folder / 'LaRebelionDeRobert').chmod(0o755)
    archive = release / (name + '.tar.gz')
    with tarfile.open(archive, 'w:gz', compresslevel=6) as tar:
        tar.add(folder, arcname=folder.name)
hash_value = hashlib.file_digest(archive.open('rb'), 'sha256').hexdigest()
(archive.with_name(archive.name + '.sha256')).write_text(f'{hash_value}  {archive.name}\n')
assert not any(folder.rglob('*.py')), 'El paquete no debe incluir archivos .py'
print(f'PAQUETE_LISTO: {archive} ({archive.stat().st_size} bytes)')
