from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import httpx

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def personajes(request: Request):
    url = "https://dragonball-api.com/api/characters?limit=20&page=1"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()

    # ✅ Extraer lista de personajes de la API
    personajes = data.get("items", [])

    # ✅ Imprimir en consola solo los nombres para confirmar
    for p in personajes:
        print(p["name"])

    return templates.TemplateResponse(
        "personajes.html",
        {"request": request, "personajes": personajes}
    )
