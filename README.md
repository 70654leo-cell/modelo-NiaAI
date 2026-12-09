# Nia AI — Modelos IA

Aplicación en Python con **FastAPI / Uvicorn** y **RAG** (*Retrieval-Augmented Generation*) que recupera fragmentos relevantes de documentos y genera respuestas contextualizadas con citación de páginas.

## Características principales

* **API y servidor web (`server.py`):** Expone el endpoint `POST /api/chat` (con soporte para modos `normal`, `conciso` y `detallado`, filtro por documento `doc` y devolución de fuentes por página) y sirve `index.html` y `LogoNiaAI.png`.
* **Flujo RAG (`RAG/ragcompleto.py`):** Recupera los fragmentos más similares a la pregunta desde el índice (`similarity_search`), los inyecta en un `ChatPromptTemplate` y responde usando un modelo local vía `ChatOllama` (`http://127.0.0.1:11434`).
* **Menú interactivo en consola (`main.py`):** Ejecuta un bucle interactivo basado en `MenuRag` (`src/menu/menu_rag.py`) para trabajar desde la terminal.
* **Exploración y pruebas (`src/modelos/`):** Scripts de práctica y comparación con distintos proveedores, memoria, persistencia, roles y prompts.

## Estructura del proyecto

* `server.py`: Servidor FastAPI principal y endpoint `/api/chat`.
* `main.py`: Punto de entrada por consola con menú interactivo (`MenuRag`).
* `main_rag.py` / `app_ui.py`: Scripts adicionales del flujo RAG y de interfaz.
* `index.html` / `prueba.html`: Páginas HTML de interfaz y pruebas.
* `LogoNiaAI.png`: Logotipo servido por la aplicación web.
* `historial.json`: Almacenamiento persistente de historial/sesiones.
* `Preguntas.txt`: Notas y comandos de referencia rápida.
* `.env`: Variables de entorno y claves (no versionado; ver `.gitignore`).
* `RAG/`: Módulos de configuración, búsqueda y pipeline RAG (`ragcompleto.py`, `config.py`, `buscar.py`).
* `src/modelos/`: Módulos de prueba de modelos (Google, Groq, Llama, local, memoria, persistencia, roles y prompts).

## Requisitos previos

* **Python** y entorno virtual (`.venv`).
* **Ollama** ejecutándose localmente en `http://127.0.0.1:11434` con el modelo configurado en `RAG/config.py` (`MODELO_CHAT`) descargado.
* Dependencias instaladas desde `requirements.txt`.

## Instalación y configuración

1. Crea y activa tu entorno virtual:
   ```bash
   python -m venv .venv
   # En Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1