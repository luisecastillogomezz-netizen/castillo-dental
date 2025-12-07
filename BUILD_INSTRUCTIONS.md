# Guía para Crear Ejecutable de Windows (.exe)

Como estás usando Linux, la forma más fácil de crear un archivo `.exe` para Windows es usando **GitHub Actions**. Esto hace que GitHub construya el programa por ti en la nube.

## Método Recomendado: Usando GitHub (Automático)

Este proyecto ya está configurado para crear el ejecutable automáticamente cada vez que subes tu código.

### Paso 1: Subir a GitHub
1.  Crea un nuevo repositorio en [GitHub.com](https://github.com/new).
2.  Sube tu código a ese repositorio (usando `git push`).

### Paso 2: Descargar el Ejecutable
1.  Ve a la página de tu repositorio en GitHub.
2.  Haz clic en la pestaña **"Actions"** (arriba).
3.  Verás un flujo de trabajo llamado **"Build Windows Executable"**. Haz clic en el más reciente (el de arriba).
4.  Baja hasta la sección **"Artifacts"**.
5.  Haz clic en **"CastilloDental-Windows-Exe"**.
6.  Se descargará un archivo `.zip`. Descomprímelo y dentro tendrás tu `CastilloDental.exe` listo para usar en Windows.

---

## Método Alternativo: Manual (Solo si tienes Windows)

Si tienes acceso a una computadora con Windows, puedes hacerlo manualmente:

1.  Instala Python en Windows.
2.  Abre la terminal y ejecuta: `pip install pyinstaller`
3.  Navega a la carpeta del proyecto y ejecuta: `pyinstaller --onefile --name "CastilloDental" main.py`
4.  El archivo estará en la carpeta `dist`.
