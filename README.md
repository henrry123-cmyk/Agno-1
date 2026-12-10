# Chef Personal IA

Agente de cocina en español construido con Agno, Gemini, una base vectorial
LanceDB y AgentOS, conectado al frontend open source `agent-ui`.

## Requisitos

- Python 3.10 o posterior.
- Node.js y npm para ejecutar `agent-ui`.
- Una clave de Google AI Studio para Gemini.

## Backend

Desde la carpeta del proyecto, activa el entorno virtual existente (o créalo
primero si aún no existe), instala las dependencias y configura la clave:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Edita `.env` y sustituye `TU_API_KEY_AQUI` por una clave válida de Google AI
Studio. Al iniciar, el backend indexa los documentos de `docs/` en
`tmp/lancedb` y levanta AgentOS en `http://localhost:7777`.

```powershell
python agente.py
```

La carga de documentos necesita una clave válida porque Gemini genera los
embeddings. El directorio `tmp/` se crea automáticamente y no se versiona.

## Frontend open source `agent-ui`

El frontend ya está incluido en `agent-ui/`. En otra terminal:

```powershell
cd agent-ui
npm install
npm run dev
```

Abre `http://localhost:3000`. El endpoint de AgentOS predeterminado del
frontend es `http://localhost:7777`. Para generar otro frontend desde cero:

```powershell
npx create-agent-ui@latest
```

Entra en la carpeta creada por el generador y ejecuta:

```powershell
npm install
npm run dev
```
