from fastapi import FastAPI

app = FastAPI()

@app.get("/BACKENDV3")
def tarea_0():
    return {"respuesta": "Primer tarea realizada"}