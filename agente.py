import os
from pathlib import Path

from dotenv import load_dotenv

from agno.agent import Agent
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.models.google import Gemini
from agno.os import AgentOS
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.vectordb.lancedb import LanceDb


ROOT_DIR = Path(__file__).resolve().parent
DOCS_DIR = ROOT_DIR / "docs"
VECTOR_DB_DIR = ROOT_DIR / "tmp" / "lancedb"

load_dotenv(ROOT_DIR / ".env")

google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key or google_api_key == "TU_API_KEY_AQUI":
    raise RuntimeError(
        "Configura una clave válida en GOOGLE_API_KEY dentro del archivo .env."
    )

# 1. Base de datos vectorial con la ruta actualizada de Agno 3.x
vector_db = LanceDb(
    uri=str(VECTOR_DB_DIR),
    table_name="recetas",
    embedder=GeminiEmbedder(id="gemini-embedding-001"),
)

# 2. Base de conocimiento unificada (Knowledge)
base_conocimiento = Knowledge(
    vector_db=vector_db,
)

# 3. Agente especializado
agente_cocina = Agent(
    name="Chef Personal IA",
    model=Gemini(id="gemini-3.5-flash-lite"),
    description=(
        "Experto amable en recetas caseras fáciles, técnicas sencillas y "
        "sustitución de ingredientes."
    ),
    instructions=[
        "Responde siempre en español, con un tono amable y claro.",
        "Limita tus respuestas a temas de cocina; rechaza amablemente "
        "cualquier pregunta que no esté relacionada con la cocina.",
        "Para recetas, presenta siempre las secciones «Ingredientes» y "
        "«Pasos» con listas claras.",
        "Busca primero en la base de conocimiento de recetas. Recurre a "
        "DuckDuckGo solo si la información no aparece allí o si hace falta "
        "consultar equivalencias de ingredientes o información nutricional "
        "actualizada.",
        "No inventes datos nutricionales; aclara cuándo son estimaciones.",
    ],
    knowledge=base_conocimiento,
    search_knowledge=True,
    tools=[DuckDuckGoTools()],
    markdown=True,
)

# 4. Conectar a AgentOS para la interfaz Open Source
agent_os = AgentOS(agents=[agente_cocina])
app = agent_os.get_app()

if __name__ == "__main__":
    # Indexa los PDFs de la carpeta docs/ en la base vectorial
    base_conocimiento.insert(path=str(DOCS_DIR))
    agent_os.serve(app="agente:app", reload=True, port=7777)