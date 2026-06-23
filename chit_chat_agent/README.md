# chit_chat_agent

Agente conversacional simple (Google ADK) que responde charla social informal en
español rioplatense y deriva todo lo demás a un agente especialista.

## Estructura

```
chit_chat_agent/
├── __init__.py     # exporta root_agent
├── agent.py         # root_agent (chit_chat_agent) + specialist_agent (placeholder)
├── prompts.py        # MODEL, descriptions e instruction como constantes
└── README.md
```

## Cómo correrlo

1. Instalar dependencias (desde la raíz del repo):

   ```bash
   pip install -r requirements.txt
   ```

2. Configurar credenciales: copiar `chit_chat_agent/.env.example` a
   `chit_chat_agent/.env` y completar `GOOGLE_API_KEY` con una API key de
   [Google AI Studio](https://aistudio.google.com/apikey).

3. Desde la raíz del repo (el directorio que contiene la carpeta
   `chit_chat_agent/`), correr alguno de:

   ```bash
   adk run chit_chat_agent
   # o, para la UI web:
   adk web
   ```

## Cómo funciona la derivación

- `root_agent` (`chit_chat_agent`) tiene como único `sub_agent` a
  `specialist_agent`, un placeholder.
- La decisión de responder directamente o derivar (`transfer_to_agent`) es
  **LLM-driven**: el modelo decide en base a la `instruction` de
  `chit_chat_agent` (reglas de comportamiento) y a la `description` de
  `specialist_agent` (qué tipo de consultas atiende). No hay parsing manual ni
  reglas `if/else` sobre el texto del usuario.

## Cómo extender la derivación

Para reemplazar el placeholder por un agente especialista real:

1. Crear el nuevo agente (con sus propios `tools`, `sub_agents`, etc.) en su
   propio módulo.
2. En `agent.py`, importarlo y pasarlo en `sub_agents=[...]` de `root_agent` en
   lugar de (o además de) `specialist_agent`.
3. Escribir una `description` precisa para el nuevo agente: es el campo que el
   modelo usa para decidir cuándo transferirle el control, así que debe dejar
   claro qué tipo de consultas resuelve.
4. Si se necesitan múltiples especialistas (técnico, legal, médico, comercial,
   etc.), agregar cada uno a `sub_agents` con su propia `description`
   diferenciada.
