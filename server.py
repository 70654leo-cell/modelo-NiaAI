from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from RAG.ragcompleto import ModeloRAG

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Nia AI")
rag = ModeloRAG()


class ChatRequest(BaseModel):
    question: str
    mode: str | None = "normal"
    doc: str | None = "todos"


def filtrar_fragmentos(fragmentos, doc: str | None):
    if not doc or doc == "todos":
        return fragmentos
    filtrados = [
        f
        for f in fragmentos
        if doc.lower() in str(f.metadata.get("source", "")).lower()
        or doc.lower() in str(f.metadata.get("file_path", "")).lower()
    ]
    return filtrados if filtrados else fragmentos


def extraer_fuentes(fragmentos, doc: str | None):
    paginas = sorted({f.metadata.get("page", 0) + 1 for f in fragmentos})
    if not paginas:
        return []
    if doc and doc != "todos":
        return [f"{doc} · Pág. {p}" for p in paginas]
    return [f"Pág. {p}" for p in paginas]


@app.get("/")
def servir_index():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/LogoNiaAI.png")
def servir_logo():
    return FileResponse(BASE_DIR / "LogoNiaAI.png")


@app.post("/api/chat")
def api_chat(req: ChatRequest):
    pregunta = (req.question or "").strip()
    if not pregunta:
        return JSONResponse(content={"answer": "", "sources": []})

    try:
        fragmentos = filtrar_fragmentos(rag.recuperar(pregunta), req.doc)
        contexto = "\n\n".join(f.page_content for f in fragmentos)

        pregunta_efectiva = pregunta
        if req.mode == "conciso":
            pregunta_efectiva = f"{pregunta}\n\nResponde de forma breve y directa."
        elif req.mode == "detallado":
            pregunta_efectiva = f"{pregunta}\n\nResponde con detalle y claridad."

        respuesta = rag.cadena.invoke({"contexto": contexto, "pregunta": pregunta_efectiva})
        fuentes = extraer_fuentes(fragmentos, req.doc)

        return JSONResponse(
            content={
                "answer": respuesta.content,
                "sources": fuentes,
            }
        )
    except Exception as exc:
        return JSONResponse(
            status_code=500,
            content={"answer": f"Error al consultar el modelo: {exc}", "sources": []},
        )