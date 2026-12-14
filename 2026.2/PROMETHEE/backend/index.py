# Ponto de entrada da Vercel: ela procura um objeto `app` neste arquivo.
# Localmente continua sendo `uvicorn app.main:app --reload`.
from app.main import app  # noqa: F401
