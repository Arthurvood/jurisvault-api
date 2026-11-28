import psycopg
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(title="JurisVault", docs_url=None)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://jurisvault.pages.dev"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {"mensagem": "API funcionando"}

@app.get("/api/saude")
def saude():
    with psycopg.connect(settings.DATABASE_URL) as conn:
        versao = conn.execute("SELECT version()").fetchone()[0]
    return {"status": "ok", "banco": versao}

from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse

ESTILO = """
<style>
  body { background: #111827 !important; }
  .swagger-ui, .swagger-ui .info .title, .swagger-ui .info p,
  .swagger-ui .opblock-tag, .swagger-ui .opblock .opblock-summary-path,
  .swagger-ui .opblock .opblock-summary-description { color: #e5e7eb !important; }
  .swagger-ui svg { fill: #e5e7eb !important; }
  .swagger-ui .opblock.opblock-get {
    background: rgba(124, 58, 237, 0.10) !important;
    border-color: #7c3aed !important;
  }
  .swagger-ui .opblock.opblock-get .opblock-summary-method { background: #7c3aed !important; }
  .swagger-ui .opblock.opblock-get .opblock-summary { border-color: #7c3aed !important; }
</style>
"""

@app.get("/docs", include_in_schema=False)
def docs_personalizado():
    html = get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="JurisVault - API",
    ).body.decode()
    return HTMLResponse(html.replace("</head>", ESTILO + "</head>"))

ESTILO = """
<style>
  body { background: #111827 !important; }
  .swagger-ui, .swagger-ui .info .title, .swagger-ui .info p,
  .swagger-ui .opblock-tag, .swagger-ui .opblock .opblock-summary-path,
  .swagger-ui .opblock .opblock-summary-description { color: #e5e7eb !important; }
  .swagger-ui svg { fill: #e5e7eb !important; }
  .swagger-ui .opblock.opblock-get {
    background: rgba(124, 58, 237, 0.10) !important;
    border-color: #7c3aed !important;
  }
  .swagger-ui .opblock.opblock-get .opblock-summary-method { background: #7c3aed !important; }
  .swagger-ui .opblock.opblock-get .opblock-summary { border-color: #7c3aed !important; }

  /* faixas "Parameters" e "Responses" */
  .swagger-ui .opblock .opblock-section-header {
    background: #1f2937 !important;
    box-shadow: none !important;
  }
  .swagger-ui .opblock .opblock-section-header h4,
  .swagger-ui .opblock .opblock-section-header label,
  .swagger-ui .tab li, .swagger-ui .tab li button.tablinks {
    color: #e5e7eb !important;
  }

  /* textos de tabelas e descrições */
  .swagger-ui table thead tr td, .swagger-ui table thead tr th,
  .swagger-ui .response-col_status, .swagger-ui .response-col_description,
  .swagger-ui .response-col_links, .swagger-ui .responses-inner h4,
  .swagger-ui .responses-inner h5, .swagger-ui .parameters-col_description,
  .swagger-ui .opblock-description-wrapper p, .swagger-ui .model-title,
  .swagger-ui .opblock-body pre, .swagger-ui label {
    color: #d1d5db !important;
  }

  /* campo de seleção (application/json) */
  .swagger-ui select {
    background: #1f2937 !important;
    color: #e5e7eb !important;
    border: 1px solid #7c3aed !important;
  }

  /* blocos de exemplo/código */
  .swagger-ui .highlight-code, .swagger-ui .microlight {
    background: #0b1220 !important;
    color: #e5e7eb !important;
  }

  /* botão Try it out / Execute */
  .swagger-ui .btn {
    background: transparent !important;
    color: #e5e7eb !important;
    border-color: #7c3aed !important;
  }
  .swagger-ui .btn.execute {
    background: #7c3aed !important;
    border-color: #7c3aed !important;
    color: #fff !important;
  }
</style>
"""