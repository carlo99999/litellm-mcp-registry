# LiteLLM local mock MCP server

Questo progetto espone un MCP server locale con tool mock (es. ora esatta, somma numeri), pronto da registrare nel proxy LiteLLM.

## Avvio

Con `uv`:

- `uv sync`
- `uv run mcp-server`

Oppure:

- `uv run python main.py`

## Tool MCP disponibili

- `ping()`: verifica che il server sia attivo
- `ora_esatta(timezone="Europe/Rome")`: ritorna data/ora ISO nel timezone richiesto
- `somma(a, b)`: ritorna la somma di due numeri
- `moltiplica(a, b)`: ritorna il prodotto di due numeri
- `echo(testo, maiuscolo=false)`: ritorna il testo in input (opzionale uppercase)
- `random_uuid()`: genera un UUID casuale v4
- `json_mock(tipo="utente")`: ritorna JSON mock (`utente`, `ordine`, `errore`)

## MCP Resources disponibili

- `info://server`: metadati server demo
- `config://sample`: configurazione mock
- `utenti://{user_id}/profilo`: resource template per profilo utente

## MCP Prompts disponibili

- `prompt_somma_guidata(a, b)`: guida l'agente a usare il tool `somma`
- `prompt_test_completo()`: smoke test completo (resource + tools)

## Registry LiteLLM

Hai già il blocco in `app/config.yaml`:

```yaml
mcp_servers:
  demo_mock:
    command: "uv"
    args: ["run", "mcp-server"]
    cwd: "/Users/c.piccinin.ext/Desktop/Progetti TS/litellm mcp registry"
```

Con questo, il proxy LiteLLM carica il server MCP dal registry/config.

## Esempio configurazione client MCP (stdio)

```json
{
  "mcpServers": {
    "demo-mock": {
      "command": "uv",
      "args": ["run", "mcp-server"],
      "cwd": "/Users/c.piccinin.ext/Desktop/Progetti TS/litellm mcp registry"
    }
  }
}
```
