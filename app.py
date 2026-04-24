from fastapi import FastAPI, Body, Path, Query

app = FastAPI()

app.title = "Practico_2"

juegos = [
    {"id": 1, "nombre": "Hades", "genero": "Roguelike", "precio": 14000, "activo":True},
    {"id": 2, "nombre": "Dark Souls", "genero": "Soulslike", "precio": 20000, "activo":True},
    {"id": 3, "nombre": "Sims 4", "genero": "Simulacion", "precio": 43000, "activo":True},
    {"id": 4, "nombre": "Silent Hills", "genero": "Survival Horror", "precio": 17000, "activo":True},
    {"id": 5, "nombre": "Bloodborne", "genero": "Soulslike", "precio": 32000, "activo":True},
    {"id": 6, "nombre": "Hollow Knight", "genero": "Metroidvania", "precio": 9800, "activo":True},
    {"id": 7, "nombre": "Resident Evil", "genero": "Survival Horror", "precio": 7500, "activo":True},
    {"id": 8, "nombre": "Castlevania: Symphony of the Night", "genero": "Metroidvania", "precio": 4100, "activo":True},
    {"id": 9, "nombre": "Elden Ring", "genero": "Soulslike", "precio": 54000, "activo":True}
]

@app.get("/juegos")         #Todos
async def get_juegos():
    return juegos

@app.get("/juegos/{id}")
async def get_juegos_by_id(
    id: int = Path(gt = 0, description= "Id del juego debe ser mayor que 0.")):
    for juego in juegos:
        if juego["id"] == id:
            return juego
    return {"detail": "Not Found"}

@app.post("/juegos")
async def crear_juego(
    id: int= Body(gt= 0),
    nombre: str= Body(min_length= 2, max_length= 45),
    genero: str= Body(min_length= 4, max_length= 20),
    precio: float= Body(ge= 0, le= 150000),
):
    nuevo_juego = {
        "id": id,
        "nombre": nombre,
        "genero": genero,
        "precio": precio,
    }
    juegos.append(nuevo_juego)
    return nuevo_juego

@app.delete("/juegos/{id}")
async def borrar_juego(
    id: int,
    logico: bool= Query(descripcion= "Mantener registro?", default=False)
):
    for juego in juegos:
        if juego["id"] == id:
            if logico:
                juego["activo"]=False,
            else:
                juegos.remove(juego)
            return {"detail": "Borrado Correctamente"}
    return {"detail": "Not Found"}
    
@app.put("/juegos/{id}")
async def editar_juego(id:int, nombre:str, genero:str, precio:float):
    for juego in juegos:
        if juego["id"] == id:
            juego["nombre"] = nombre
            juego["genero"] = genero
            juego["precio"] = precio
            return juego
    return {"detail": "Not Found"}