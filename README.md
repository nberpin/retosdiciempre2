# 🐍 Curso Python: 10 retos con pytest y uv

¡Bienvenido/a a la colección de retos de Python!

En este proyecto encontrarás **10 retos prácticos**, ordenados de menor a mayor dificultad. En cada reto tendrás que completar una función en Python y comprobar tu solución mediante pruebas automáticas con **pytest**.

Utilizaremos **uv** para gestionar el entorno virtual y las dependencias del proyecto. El profesor facilitará el archivo `pyproject.toml`; **el alumnado no tiene que crearlo ni modificarlo**.

---

## 1. Preparar el ordenador

Necesitas tener instalados:

- Python.
- [uv](https://docs.astral.sh/uv/).
- Visual Studio Code.
- La extensión Python de Microsoft para Visual Studio Code.

Comprueba que Python y uv están disponibles desde una terminal:

```bash
python --version
uv --version
```

En algunos equipos puede ser necesario utilizar `py --version` o `python3 --version`.

---

## 2. Descargar y abrir el proyecto

1. Descarga el repositorio de GitHub o clónalo siguiendo las indicaciones del profesor.
2. Descomprime el proyecto si lo has descargado como ZIP.
3. Abre Visual Studio Code.
4. Selecciona **Archivo → Abrir carpeta** y abre la carpeta principal del proyecto, aquella en la que se encuentra `pyproject.toml`.
5. Abre una terminal integrada desde **Terminal → Nueva terminal**.

Es importante abrir la carpeta principal del proyecto y no solamente una carpeta de reto.

---

## 3. Preparar el entorno con uv

En la terminal, situado en la carpeta principal del proyecto, ejecuta:

```bash
uv sync
```

Este comando prepara el entorno virtual del proyecto (carpeta `.venv`) e instala las dependencias declaradas en `pyproject.toml`, incluida pytest si está declarada allí.

Si el profesor actualiza las dependencias o facilita un nuevo archivo de bloqueo `uv.lock`, vuelve a ejecutar:

```bash
uv sync
```

**No necesitas activar manualmente el entorno virtual.** Utilizaremos `uv run` para ejecutar los comandos dentro del entorno del proyecto.

---

## Cómo trabajar
1. Abre `reto_XX.py` y lee el enunciado y los ejemplos.
2. Sustituye `pass` por tu implementación.
3. Guarda el archivo.
4. Ejecuta las pruebas del reto.
5. Corrige tu código hasta que todas las pruebas pasen.

**Importante:** los archivos de test son pruebas públicas. No contienen las soluciones, pero sí muestran algunos casos que tu función debe superar.
