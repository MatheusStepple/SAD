# No plano gratuito do Render o servidor dorme depois de 15 min sem acesso
# e leva quase 1 minuto para voltar. Para o site não ficar esperando, a própria
# API chama o seu endereço público a cada 10 min. O Render define
# RENDER_EXTERNAL_URL sozinho; fora dele (local, testes) nada acontece.

from __future__ import annotations

import os
import threading
import time
import urllib.request

INTERVAL_S = 10 * 60


def _loop(url: str) -> None:
    while True:
        time.sleep(INTERVAL_S)
        try:
            urllib.request.urlopen(f"{url}/health", timeout=30).close()
        except Exception:
            pass


def start() -> None:
    url = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
    if url:
        threading.Thread(target=_loop, args=(url,), daemon=True).start()
