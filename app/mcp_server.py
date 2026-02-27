from datetime import datetime
import json
import os
import random
from uuid import uuid4
from zoneinfo import ZoneInfo

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("demo-mock-server")


@mcp.tool()
async def ping() -> str:
    """Verifica rapida che il server MCP sia attivo."""
    return "MCP server attivo."


@mcp.tool()
async def ora_esatta(timezone: str = "Europe/Rome") -> str:
    """Restituisce data e ora corrente nel fuso indicato (es: Europe/Rome, UTC)."""
    try:
        now = datetime.now(ZoneInfo(timezone))
    except Exception:
        return f"Timezone non valida: {timezone}"
    return now.isoformat()


@mcp.tool()
async def somma(a: float, b: float) -> float:
    """Somma due numeri e ritorna il risultato."""
    return a + b


@mcp.tool()
async def moltiplica(a: float, b: float) -> float:
    """Moltiplica due numeri e ritorna il risultato."""
    return a * b


@mcp.tool()
async def echo(testo: str, maiuscolo: bool = False) -> str:
    """Ritorna il testo passato in input, utile per test veloci."""
    return testo.upper() if maiuscolo else testo


@mcp.tool()
async def random_uuid() -> str:
    """Genera un UUID casuale v4."""
    return str(uuid4())


@mcp.tool()
async def json_mock(tipo: str = "utente") -> dict:
    """Ritorna payload mock predefiniti per test di integrazione."""
    if tipo == "utente":
        return {
            "id": "u_001",
            "nome": "Mario Rossi",
            "email": "mario.rossi@example.com",
            "attivo": True,
        }
    if tipo == "ordine":
        return {
            "id": "ord_1001",
            "utente_id": "u_001",
            "totale": 149.9,
            "valuta": "EUR",
            "stato": "confermato",
        }
    if tipo == "errore":
        return {"errore": {"codice": "MOCK_400", "messaggio": "Richiesta di test non valida"}}

    return {
        "errore": {
            "codice": "MOCK_UNKNOWN_TYPE",
            "messaggio": f"Tipo '{tipo}' non supportato. Usa: utente, ordine, errore.",
        }
    }


@mcp.resource("info://server")
def resource_info_server() -> str:
    """Resource statica con informazioni del server demo."""
    payload = {
        "name": "demo-mock-server",
        "version": "0.1.0",
        "features": ["tools", "resources", "prompts"],
    }
    return json.dumps(payload, ensure_ascii=True, indent=2)


@mcp.resource("config://sample")
def resource_config_sample() -> str:
    """Resource statica con configurazione mock."""
    payload = {
        "env": "local",
        "timeout_seconds": 30,
        "retry": 2,
    }
    return json.dumps(payload, ensure_ascii=True, indent=2)


@mcp.resource("utenti://{user_id}/profilo")
def resource_utente_profilo(user_id: str) -> str:
    """Resource template con profilo mock per uno user_id."""
    payload = {
        "id": user_id,
        "nome": f"Utente {user_id}",
        "ruolo": random.choice(["admin", "developer", "viewer"]),
        "attivo": True,
    }
    return json.dumps(payload, ensure_ascii=True, indent=2)


@mcp.prompt()
def prompt_somma_guidata(a: float, b: float) -> str:
    """Prompt pronto per testare l'uso del tool somma."""
    return (
        "Usa il tool `somma` con i parametri ricevuti e "
        f"rispondi solo con il numero finale. a={a}, b={b}"
    )


@mcp.prompt()
def prompt_test_completo() -> str:
    """Prompt di smoke test per tools e resources."""
    return (
        "Esegui un test MCP completo: "
        "1) leggi info://server, "
        "2) leggi utenti://u_001/profilo, "
        "3) chiama ora_esatta con timezone=Europe/Rome, "
        "4) chiama somma con a=3 e b=5, "
        "5) restituisci un report breve."
    )


def run() -> None:
    import uvicorn

    uvicorn.run(
        "mcp_server:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
    )


def _build_asgi_app():
    try:
        return mcp.streamable_http_app(path="/mcp")
    except TypeError:
        try:
            return mcp.streamable_http_app("/mcp")
        except TypeError:
            return mcp.streamable_http_app()


app = _build_asgi_app()

if __name__ == "__main__":
    run()